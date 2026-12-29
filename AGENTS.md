# Working in Grimoire

- Keep skills at `skills/<domain>/<name>/SKILL.md`. Use `uv run skills new <domain>/<name>` and complete the prompts per [the authoring guide](docs/AUTHORING.md).
- Keep reusable procedures in skills and project facts in the owning project. Isolate Codex link handling in `src/grimoire/installation.py`.
- Regenerate `docs/CATALOG.md` with `uv run skills catalog` after skill changes. Run `uv lock` after dependency changes.
- Run the [README checks](README.md#local-checks-and-ci) from the root, including locked sync, Ruff lint and format checks, pytest, CLI help, list, validation and catalog check.
- Test with temporary source trees and explicit temporary targets. Keep fixtures out of the collection and personal skill directory.
