---
name: combine-workflow
description: Stage-based Combine workflow for DeepSeek when a task needs evidence, architecture, implementation, verification or isolated execution without fixed agent roles.
---

# Combine workflow

Functions formerly assigned to fixed agents belong to stages. Execute a stage in the main session by default. An isolated subagent may execute one self-contained stage to contain logs, but it does not redefine the stage or choose a model.

Create or update `docs/TASK.md` from `{{COMBINE_ROOT}}/templates/TASK.md` only when the task spans stages or must survive compaction. Do not add paperwork to a small clear task.

## Stages

1. **Dialogue and clarification.** Record the goal, hard constraints and owner's decision. No final artifact while the task itself is unclear.
2. **Evidence and problem analysis.** Gather only evidence needed for the next decision. For broad code search, use the on-demand graph through `combine-memory` before rereading the repository. Record unknowns and done-criteria.
3. **Architecture analysis/creation.** For uncertainty, cross-module changes, protocols, critical code or contested trade-offs, analyze the existing architecture or create a new one. Return decisions, alternatives, invariants, affected files and acceptance criteria. Include a threat model for untrusted input, network, credentials, permissions or cryptography. Skip this stage for routine work.
4. **Plan.** Split the approved direction into necessary stages, each with a done-criterion and execution context. Remove empty stages, including TRIZ and skeleton steps that add no value.
5. **Minimal skeleton.** When useful, create the smallest structure, stubs or design outline that makes the plan testable. Run the build/basic checks before accepting a code skeleton. Skip it when direct implementation is smaller and safer.
6. **Build-up.** Implement only the approved behavior. Reopen architecture analysis when evidence contradicts the plan instead of silently patching around it. Load one TRIZ reference only for an active unresolved contradiction.
7. **Verification.** Run the real build, tests and the owner's scenario. For security-related changes, inspect untrusted input, paths, permissions, dependencies and secrets; use an isolated review only when its independence is useful. Invoke `combine-verify` before reporting completion.
8. **Closing and learning.** Collapse isolated work to result, changed files, checks and limits. Update TASK. Offer causal analysis as a separate stage only for an unclear or recurring failure; record only verified reusable lessons.

## Isolated stage packet

Give the isolated executor only the goal, hard constraints, exact paths, relevant decisions and done-criterion. Require a compact handoff: result, changed files, commands and actual results, unverified items, and any sanitized lesson candidate. Context isolation is not filesystem isolation: parallel writers need separate owner-approved worktrees or must not write concurrently.

## Conditional TRIZ

If `combine-triz` is installed, use its navigator for a contradiction, deadlock or contested trade-off. Follow one route and one gate at a time, record only the resulting decision in TASK, and return to this workflow. If it is absent, continue ordinary analysis without calling missing skills.
