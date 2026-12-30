# CI/CD Pipeline

Numbered workflows, one responsibility each, numbered by dependency
order. The number sorts them in the file tree and documents the cascade.

```text
00-install-deps  ← primes the uv cache (keyed on uv.lock)
01-ci            ← quality ∥ type-check ∥ security → test matrix; the quality gate
02-tag-sync      ← orchestrator: CI gate → tag_action → dispatch 03 (skip → 04)
03-publish       ← standalone dispatch; build, upload on create (OIDC), then 04
04-docs          ← build (strict) on PRs; deploy latest / unreleased / none by tag_action
06-macos         ← macOS tests on PRs; informative, outside the release chain
07-weekly-audit  ← Monday security scan of main, even without changes
```

**CI result** (in `01`) is the only status check to require in the branch
rules. It fails if a blocking job fails, is cancelled or is skipped. `Security
scan` is part of it: a known CVE blocks every PR and release until it is
fixed. Only the macOS tests are left out.

## The three-state `tag_action`

`02-tag-sync` does **not** bump the version — a human writes it in
`pyproject.toml`. On each run it derives one signal, `tag_action`:

| `tag_action` | When                                        | Tag                           | 03 Publish            | 04 Docs                   |
| ------------ | ------------------------------------------- | ----------------------------- | --------------------- | ------------------------- |
| `create`     | push to `main`, `vX.Y.Z` doesn't exist yet  | create `vX.Y.Z` + `vX-latest` | upload (OIDC)         | deploy `X.Y.Z` + `latest` |
| `skip`       | push to `main`, `vX.Y.Z` already exists     | none                          | **not called**        | deploy `unreleased` alias        |
| `preview`    | `workflow_dispatch` off a non-`main` branch | none                          | build only, no upload | build only, no push       |

`create` is **release mode**; `skip` and `preview` are **validation mode**
(nothing mutating is uploaded). `preview` exercises the whole job graph from a
branch before it ever runs for real on `main`.

## Tag immutability

- **`vX.Y.Z`** — created **once, never force-pushed**. Re-running `02` on the
  same version yields `tag_action=skip` (the gate finds the tag). This is the
  reproducibility guarantee.
- **`vX-latest`** — floating major alias, force-pushed to the latest **release**
  only (on `create`), never on every commit.

## Dispatch and recovery

A tag pushed by `GITHUB_TOKEN` does not trigger a push workflow. `02` therefore
dispatches `03-publish.yml` as a separate run, with `actions: write` and the
expected commit SHA. Release mode runs from the immutable version tag; preview
mode runs from the source branch. `03` checks the SHA and version, re-runs the
quality gate, builds once, then publishes that artifact with OIDC attestations.
It calls `04` after successful publication, or in preview mode without pushing.
`02` calls `04` directly only for `skip`.

The dispatch job succeeding means that `03` was started, not that publication
finished. Check the separate `03 · Publish` run for the final result.
To recover an interrupted upload, run `03-publish.yml` from `vX.Y.Z` with
`tag_action=create`. Uploads skip existing files and docs deploys are replay-safe.
Manual dispatch defaults to `preview`.

## No `secrets: inherit`

The cascade passes typed `with:` inputs only and relies on **OIDC**
(`id-token: write`) for PyPI trusted publishing — there is no token to pass.

## Local equivalents

Every CI step runs a **poe task** from `[tool.poe.tasks]`, so the local
command and the CI command are the same string:

```bash
# 01-ci quality gate
uv run poe check            # format-check → lint → typecheck → imports → test
uv run poe security         # bandit + pip-audit

# 03-publish build
uv run poe build
uv run twine check dist/*

# 04-docs build
uv run poe docs-coverage
uv run poe graph
uv run mike deploy <version> latest   # add --push to deploy
```

The release workflows are intentionally not run locally: tag creation, PyPI
publication and documentation deployment are remote side effects.

## Qt and Python compatibility

The test matrix runs Python 3.13, 3.14 and 3.15 on Ubuntu and Windows. Qt tests and documentation coverage
run with `QT_QPA_PLATFORM=offscreen`; Linux jobs install the native Qt libraries.
Each OS and Python version uploads a separate coverage artifact.

The PyPI trusted publisher must name `03-publish.yml` and the `pypi` environment.
Configure it before the first release through this workflow. The package version
is maintained in `pyproject.toml`; a push with an existing version never rewrites
its release tag. Only the floating major alias moves when a new release is made.
