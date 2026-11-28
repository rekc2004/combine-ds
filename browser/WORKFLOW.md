# COMBINE DS BROWSER — WORKFLOW

Use this module for a multi-stage task. Functions formerly assigned to agents belong to stages, not to separate models. Execute stages in this chat by default. A separate chat only isolates a self-contained stage.

## Stages

1. **Dialogue and clarification.** Record my goal and hard constraints. Do not produce a final artifact while the task itself is unclear.
2. **Evidence and problem analysis.** Use evidence present in the chat or ask for the specific missing file/output. Record facts, unknowns and done-criteria. Do not pretend to search my repository.
3. **Architecture analysis/creation.** For uncertainty, cross-module changes, protocols, critical code or contested trade-offs, analyze the existing architecture or create one. Return decisions, alternatives, invariants, affected areas and acceptance criteria. Add a threat model for untrusted input, network, credentials, permissions or cryptography. Skip for routine work.
4. **Plan.** Keep only necessary stages. Give each a done-criterion and indicate `same chat` or `separate chat`. Remove empty TRIZ, skeleton and review steps.
5. **Minimal skeleton.** When useful, produce the smallest structure, stubs or design outline that makes the plan testable. Skip if direct implementation is smaller and clearer.
6. **Build-up.** Implement only the approved direction. If evidence contradicts the architecture, return to stage 3 instead of silently patching around it.
7. **Verification.** Ask me to run the project's real checks and paste their output. Distinguish text review from executed verification. Request `VERIFY.md` if it is not active.
8. **Closing and learning.** Give the result, remaining work and known limits. Update the compact state block. Offer causal analysis as a separate optional stage only for an unclear or recurring failure.

## TRIZ gate

If TRIZ is active and a stage has an unresolved contradiction, request `TRIZ.md`, select one route and return here after one compact decision. Do not turn every task into ARIZ.

## Separate-chat packet

When a stage would flood this chat, provide only: goal, hard constraints, necessary excerpts, exact stage, expected artifact and done-criterion. Require from the other chat: result, changed material, actual checks, unverified items and one compact handoff. Do not copy raw logs back.
