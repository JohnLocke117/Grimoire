---
name: create-handoff
description: Create a short, chat-only Markdown brief for moving to the next roadmap step, resuming unfinished work or continuing a discussion in a fresh conversation or with another agent.
---

# Create a handoff

Give the next agent the minimum context needed to continue effectively.
Briefly orient them, explain what just changed and focus on what comes next.
Use this for session transfers. Skip routine summaries and status reports.

## Find the next task

Read the latest request, including any destination task supplied alongside
`$create-handoff`. Look for an agreed roadmap, architecture decision or plan
in the conversation and accessible project materials. Preserve step names,
identifiers and order. Cite the relevant document and section. Show only the
current position and adjacent steps needed to understand the transition.

Select the continuation in this order, discarding superseded instructions:

1. The user's latest explicit direction, including a deliberate change of plan.
2. The next eligible step in the agreed roadmap.
3. A follow-up agreed in the conversation.
4. Unfinished work at the current stopping point.
5. **Undecided** if none applies. Offer at most one short, clearly labeled
   suggestion with a reason. Leave the decision open.

Check prerequisites even when the destination is explicit. If a step is
blocked, name the blocker and the first action to resolve it. Flag deviations
from the plan. If several branches are equally plausible, identify the choice
instead of silently picking one. Ask for clarification only if the ambiguity
prevents a useful handoff.

## Keep what changes the next agent's actions

- Treat earlier handoffs as background. Write a fresh brief from the latest
  state. Drop resolved blockers, repeated history and obsolete plans.
- Use targeted read-only inspection where useful. Check relevant instructions,
  artifacts, Git status, diffs and existing results. Distinguish observations
  from prior reports, flag discrepancies and avoid attributing unrelated edits.
  Do not run builds, tests or implementation steps to prepare a handoff.
- Reference accessible documents and files by relative path. Preserve essential
  chat-only decisions, rationale, constraints and unsaved work. If the receiver
  lacks a resource, include the critical detail or say what must be supplied.
  For creative work this may be a selected draft, reference or feedback.
- Separate completed work from verification. Summarize successful checks in
  one line. Expand on failures, skipped checks or failed approaches only when
  they affect continuation. Never invent results, decisions or acceptance criteria.
- Preserve active instructions, including Ask or planning mode. Do not revive
  expired restrictions or turn a suggestion into user intent or authorization.

## Write and check the brief

Use [the handoff template](references/handoff-template.md). Give the most
space to the next agreed task. If it is undecided, keep that section short.
Omit empty sections and merge related points. Never pad to hit a word count.

- **Brief** — about 100–200 words.
- **Standard** — about 250–500 words by default, usually 300–400 for a roadmap transition.
- **Detailed** — about 500–1,000 words when requested or needed for complexity.

Check that the reader knows where work stopped, what to do first or decide,
and which constraints matter. Remove repetition, secrets and sensitive values.
End with a short prompt in the user's voice consistent with the stated scope.

Return only the Markdown handoff in chat, from title through prompt. No preamble
or closing offer. Never create or update files, commit, publish, send anything
externally or begin the next task as part of a handoff.
