# COMBINE DS BROWSER — TRIZ

Use only for an active contradiction, deadlock or contested trade-off after the goal and constraints are known. Select one route, produce one compact decision and return to `WORKFLOW.md`. Do not run the whole table.

| Situation | Route | Required output |
|---|---|---|
| Improving X worsens Y | M2 contradiction | Name X, Y, the physical conflict and the invariant to preserve |
| Every option violates a constraint | A1 mini-task | Restate the smallest useful change with minimal new harm/cost |
| Goal is clear but direction is unclear | A3 ideal result | Describe the useful result achieved by existing resources, then identify the barrier |
| The design is cumbersome or redundant | M7 trimming | Remove/merge a carrier while preserving its useful function; name what must survive |
| Cause of a recurring defect is unclear | M6 causal chain | Evidence → causes → controllable cause → falsifying check; no invented root cause |
| Architecture trade-off is contested | M3 selection | One goal/cost pair and one selection criterion; compare only relevant options |
| A stage can be tested cheaply | P27 disposable test | Smallest reversible experiment and its acceptance threshold |
| Plan needs split or merge | P1/P5 | Split independent work or merge dependent work; explain the dependency |
| Chosen answer needs harm check | A9/P13/P22 | Check the original contradiction and any moved/new harm before acceptance |
| A verified result should transfer | A10/A11 | One reusable rule, scope and verification; skip if not reusable |

## Gate

1. Write the selected route and its required output in at most 150 words.
2. State the next testable action. Stop the TRIZ detour.
3. If two attempts remain blocked, request new evidence or replan; do not scan more theory.
4. Record only the decision in the state block. Keep detailed reasoning out of it.

If this module was requested but no real contradiction exists, say so and return to ordinary work.
