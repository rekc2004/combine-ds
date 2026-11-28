---
name: combine-verify
description: Verify a code, design or review deliverable before reporting completion, and run a focused self-review before commit.
---

# Verify the actual deliverable

1. Identify the project's standard build and test commands from its files; do not assume a framework or command.
2. Run the checks covering the change on the deliverable itself.
3. Exercise the owner's original scenario end to end when the environment permits. Imports and compilation alone are not the scenario.
4. Report actual results: commands, passed/failed/skipped counts and anything not run.
5. Do not call work done while a covering check is red or the implementation is partial. Do not fix unrelated failures.

## Focused self-review

- The change does what was asked, without unrelated edits.
- Files, network input, paths and names are treated as untrusted at their boundaries.
- No credentials, personal data or private paths entered code, logs or release files.
- New behavior and its failure case have a check where the project has tests.
- Existing public interfaces remain intact unless the owner requested a change.

Return concrete findings with file and line, or `no findings`. Record verification and remaining limits in `docs/TASK.md` when that file is active.
