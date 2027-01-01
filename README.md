# Grimoire

Grimoire keeps reusable agent procedures in one Git checkout. Install a skill once
and local Codex projects can read edits through a directory symlink.
Use `$create-handoff` after installation to prepare a
chat-only Markdown handoff for a fresh conversation.
Use `$current-status` for a brief, read-only update on progress and next steps.
Use `$complete-phase` to review, finish and verify an agreed phase.
[Browse the generated catalog](docs/CATALOG.md).

## Quick start

Use Git, [uv](https://docs.astral.sh/uv/) and Python 3.11+ on macOS or Linux.
Run these commands from the checkout root.

```sh
uv sync --locked
uv run skills --help
uv run skills list
uv run skills validate
uv run skills status
```

Sync sets up the checkout's Python environment. Skill installation is a separate,
explicit step. See [authoring](docs/AUTHORING.md) to add a skill and
[installation](docs/INSTALLATION.md) to make it available to local Codex.

## Local checks and CI

Run the same sequence as GitHub Actions on pushes and pull requests.

```sh
uv sync --locked
uv run ruff check .
uv run ruff format --check .
uv run pytest
uv run skills --help
uv run skills list
uv run skills validate
uv run skills catalog --check
```

Tests use disposable source and installation directories. Keep `uv.lock` under
version control and refresh it with `uv lock` when dependencies change.
