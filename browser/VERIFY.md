# COMBINE DS BROWSER — VERIFY

Before reporting a change as done:

1. Identify what was actually produced and which of my requirements it must satisfy.
2. Review only the relevant material for scope violations, missing constraints, untrusted input, secrets and broken interfaces.
3. Give concrete findings with quoted location or section; if none, say `no findings`, not `perfect` or `secure`.
4. For code, provide the project's real build/test commands when known and ask me to run them. Never claim you executed them in the browser.
5. Separate:
   - **Checked by reasoning:** what you inspected in the pasted material.
   - **Checked by execution:** only results actually pasted into this chat.
   - **Not checked:** live behavior, missing files, unrun tests and external integrations.
6. If a pasted check failed, do not declare completion. Propose the smallest correction tied to the actual error.

Finish with a compact owner-facing report: result, actual evidence, remaining limits and next action.
