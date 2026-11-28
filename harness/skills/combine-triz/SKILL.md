---
name: combine-triz
description: Conditional TRIZ and staged ARIZ for an active contradiction, deadlock or trade-off; load one small reference and return to the Combine workflow.
---

# TRIZ navigator

Use after the goal and hard constraints are known. Do not turn routine work into an ARIZ exercise. Codes: A = ARIZ, M = modeling, P = principles. Read only the reference for the selected code.

| Symptom | Route | Required compact output |
|---|---|---|
| Every option violates a constraint | A1 | Mini-task and conflict model |
| Improving X worsens Y | M2 | Named X/Y pair |
| Direction is unclear although the goal is clear | A3 | Ideal final result before solutions |
| Solution is cumbersome or expensive | M7 | Functions to trim, preserving useful functions |
| Tool/architecture trade-off | M3 | One goal/cost cell |
| System stopped evolving | M4 | One development-law question |
| Interaction between parts is unclear | M5 | One su-field model |
| Defect or recurring failure | M6 | Evidence-backed causal chain |
| Redundant or missing function | M7 | Trim/strengthen list |

## References

- A1–A11: `references/ariz/01-frame.md`, then only the next file requested by its gate.
- M1–M7: `references/modeling/m1-mini-task.md` through `m7-function.md`; choose the matching file, not the whole directory.
- P1–P40: `references/principles/01-10.md`, `11-20.md`, `21-30.md` or `31-40.md`; select one range, then 2–3 transformations.

## Workflow-stage entry

- Dialogue with conflicting constraints: M1/A1.
- Problem analysis: M2/M4/M5/M6 or A1/A2/A4/A7 by symptom.
- Architecture and plan: M7/A8; P1/P5/P27 only when selected by the issue.
- Skeleton: P9/P10/P16/P26 when preparation, partial solution or a mock is useful.
- Build-up: M6/A7 and selected P operators.
- Verification: A9/P13/P22/M7.
- Closing: A10/A11/P23 for a verified reusable result; optional M6 for a recurring defect.

After each reference, record one decision in `docs/TASK.md` if active, close the reference and return to `combine-workflow` when a testable direction exists. After two blocked attempts, change route or replan; do not scan the whole pack.
