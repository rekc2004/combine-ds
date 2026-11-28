# Optional Inkling through MCP

Status: **proposal, not installed and not yet a ready MCP adapter**. The base DeepSeek distribution works without Inkling.

Offer this only for local private batch reading, summarization, log triage or drafts. Inkling is not a replacement for the main DeepSeek model and its output must be verified by the main session.

## Intended shape

1. With explicit owner approval, locate or install the existing Inkling/llama.cpp runtime. Reuse the verified global TOOLS record before searching disks.
2. Add a small local stdio MCP adapter exposing one `ask` tool. The adapter calls the existing one-shot `ask.py`; it does not make Inkling a DSH subagent.
3. Keep the default one-shot lifecycle: start llama.cpp hidden only when needed and stop it only if this call started it. `--keep-server` is an explicit owner choice. No resident process is required by Combine.
4. Register the adapter in DSH as an MCP server. DSH will expose the tool as `mcp__inkling__ask`.
5. Verify `tools/list`, one real `ask` call, hidden startup, shutdown when self-started, preservation of an already running server and recovery from a stopped server.

## DSH connection pattern

After the adapter exists, merge this row into the chosen DSH patch layer; do not overwrite an existing `cordis.patch.yml`:

```yaml
- insert:
    - id: mcp-inkling
      name: '@deepseek-ai/dsh-mcp-client'
      config:
        serverName: inkling
        transport: stdio
        command: python
        args: ["<absolute-path-to>/inkling_mcp.py"]
        env: {}
        cwd: !!js process.cwd()
```

A temporary check can use `dsh web --patch <overlay-file>`. Do not add this configuration while `<absolute-path-to>/inkling_mcp.py` is still a placeholder.

Official DSH MCP behavior and configuration pattern: https://deepseek-harness.github.io/deepseek-harness/en/guide/mcp-memory

## Boundaries

- No API keys in the overlay, PROJECT, TOOLS or shared lessons.
- The adapter is not currently shipped; installation commands and a claimed working MCP connection would be premature.
- The existing OpenAI-compatible HTTP endpoint is not an MCP server by itself.
- Do not promise concise output: Inkling may place reasoning in its normal content. The main session validates the result.
