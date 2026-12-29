# Handoff — <Project> — <Current step> → <Next step>

Adapt the title when there is no agreed destination. Remove all instructions
and placeholders. Use the sections selectively and always end with the prompt.

## Context

In one or two sentences, identify the initiative and where this step fits.
Point to the relevant roadmap or architecture section if available.

## Just completed

Summarize this step's outcome, key changes and implications for the next step.
Mention only useful entry points and decisions. Include a compact verification
result and any consequential gaps. For partial work, use “Progress so far”
and give the exact stopping point.

## Next task — <Agreed step, Resume…, Decision needed or Undecided>

Choose the matching case. Include only details supported by the available context.

- **Agreed step** — Give the objective, first action, scope, dependencies,
  relevant files or references, exclusions and observable completion criteria.
- **Resume** — Identify what remains, the immediate blocker or next action,
  and which checks still need to pass.
- **Decision needed** — For unresolved architecture or design, state the
  decision, viable options and trade-off. Label any recommendation explicitly.
- **Undecided** — Say no next task has been agreed. Optionally add a single
  suggestion and why it might help. Do not draft a new roadmap.

## Important notes

Keep only constraints, gotchas or lessons that affect the next action and
have not already been covered.

## Continuation prompt

Write one to three sentences for the user to paste with the brief. Refer to
the handoff, identify the next action or unresolved choice, and carry forward
any active restrictions. Avoid repeating the summary or assuming permission.

```text
Use the handoff above to continue <initiative>. Start with <first action or decision>.
```
