# Authoring a skill

Run commands from the checkout root after `uv sync --locked`. The example below
illustrates a future skill.

1. Pick a domain and a unique action name. Run
   `uv run skills new workflow/summarize-review`. This creates
   `skills/workflow/summarize-review/SKILL.md` without installing anything.
2. Replace every `[TODO: …]` prompt. Keep the YAML delimiters and quoted name.
   Describe the action and its trigger. Write concrete steps, inputs, checks
   and expected output. Remove irrelevant guidance. Unfinished scaffolds fail
   validation by design.
3. Add `references/`, `scripts/`, `assets/` or agent metadata only as needed.
   Use paths relative to the skill directory. Keep project facts in their
   owning project and always-applicable repository rules in `AGENTS.md`.
4. Run the commands below, inspect the catalog link, then run the
   [full local checks](../README.md#local-checks-and-ci). Include the regenerated
   catalog with the skill changes. Regenerate after removals or renames too.

```sh
uv run skills validate
uv run skills catalog
uv run skills catalog --check
uv run skills list
```

## Rules

The [Agent Skills specification](https://agentskills.io/specification) requires
a string name matching the directory (1–64 characters) and a nonblank description
(1–1024 characters). Quote YAML values that might parse as numbers or booleans.
Review optional metadata against the specification yourself.

Grimoire additionally uses exactly two directory levels, lowercase ASCII letters
and digits separated by single hyphens, and unique names across domains. Use
real directories and a regular manifest. Include instructions beyond headings
and comments. Validation checks structure and required fields, while human
review determines whether the instructions are useful.

Discovery ignores hidden entries and README files at collection and domain
level. Nested resources stay part of their parent skill. The scaffold template
lives outside discovery in `templates/skill/SKILL.md.tmpl`.
