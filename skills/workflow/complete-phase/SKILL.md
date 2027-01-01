---
name: "complete-phase"
description: Review and finish an explicitly requested phase, feature or implementation by fixing remaining gaps, verifying requirements and updating relevant project records.
---

# Complete a phase

Use when the user explicitly asks to finish or wrap up a defined scope. A
question like “Is Phase 3 done?” calls for read-only status. In Ask, planning
or review-only mode, inspect existing evidence and report findings without
edits, generated artifacts or checks that can change state.

## Define done

Read project instructions and inspect the working tree, including committed,
staged, unstaged and untracked work relevant to the phase. Compare each agreed
requirement with implementation and verification evidence. Apply the user's
latest decisions. When there's no plan, derive a narrow checklist from the
stated goal and existing contracts. Label assumptions and finish independent
work before asking about a material decision.

## Review and finish

- Trace the main flow and likely failure paths. Check correctness, error
  handling, regressions, compatibility and coverage. Consider authorization,
  privacy, accessibility, performance or migrations where relevant.
- In implementation mode, fix confirmed gaps in scope and add focused
  regression coverage where practical. Preserve unrelated and in-progress
  edits. Defer destructive operations, unresolved breaking changes and scope
  expansions pending a decision. Get separate authorization for commits,
  pushes, merges, releases, deployments and external tracker changes.
- Run focused checks first, then required project checks as feasible. Review
  the final diff, including generated changes. Fix failures introduced by the
  work and rerun affected checks. Distinguish baseline failures from new ones
  and unknown causes. Record skipped checks and what they leave unverified.
- Update relevant existing local records. Mark only verified requirements
  complete, preserve deferred items and blockers, and stop at the phase boundary.

## Give the verdict

- **Complete** — all agreed requirements are met and required checks passed.
- **Verification pending** — implementation appears finished and required
  verification is still missing.
- **Incomplete** — required work or a failing acceptance check remains.
- **Blocked** — a concrete dependency or decision prevents further required
  work. Name the action that unblocks it.

Lead with one verdict and its reason. Summarize changes, checks, unresolved
blockers and the next action. Label optional improvements separately. In
review-only mode, give findings and confirm the review was read-only. Aim for
under 200 words unless findings warrant more. If the user also requests a
session transfer, provide a chat-only handoff using `create-handoff` when available.
