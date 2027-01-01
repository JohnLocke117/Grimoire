---
name: "current-status"
description: Give a brief, read-only update on progress, readiness or what comes next for an app, feature, phase or plan.
---

# Current status

Answer in chat with read-only inspection. Use this for status questions,
including whether a phase is done. Phase closure and session transfers have
their own workflows.

## Establish the facts

1. Identify the subject and relevant branch or environment. Ask one concise
   question only if ambiguity prevents a useful answer.
2. Compare the latest agreed plan and user decisions with available evidence.
   Inspect relevant conversation, instructions, files, Git history and diffs,
   existing check results, issues, PRs or CI. Use read-only search or connectors
   when they help. Keep private project details out of public queries.
3. Flag contradictions, stale evidence and material unknowns. Distinguish
   implementation, verification and deployment. A checked box is a claim,
   test files show intended coverage, and local code shows local state.
4. Preserve the plan's step names and order. Identify the next eligible step
   and its prerequisites, or say the plan is complete. Say when the plan is
   inaccessible. If there's no agreed plan, label proposed actions as suggestions.

Skip any inspection that would change state. Do not write files, edit trackers,
install packages, fetch into Git, run builds, tests or formatters, start
services, trigger jobs or send messages. State any resulting limitation. If
asked to check and fix something, report the status and proposed fix in chat.

## Give the update

Lead with a one-sentence verdict. Use **What works**, **Remaining** and **Next**
where useful. Use **Suggested next steps** for proposals. Give up to three
ordered actions, most useful first. Cite relevant evidence or the plan section
when it helps. Omit empty headings, raw logs and unsupported percentages. Aim
for under 150 words unless asked for more.
