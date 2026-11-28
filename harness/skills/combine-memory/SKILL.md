---
name: combine-memory
description: Find verified tools and reusable code, maintain PROJECT and sanitized shared lessons, or build/query the project graph on demand without automatic hooks.
---

# Memory and reuse

## Find before searching or writing

- To locate a known program, model or resource, run `python {{COMBINE_ROOT}}/tools/registry.py find <name-or-alias> --project <project-root>`.
- Before writing a helper, inspect relevant PROJECT entries and the code graph. Reuse or adapt a verified function unless the owner requires an independent implementation.
- Read only matching records and relevant PROJECT sections, never the whole memory by default.

## Maintain without truncation

- Keep durable architecture, document maps, exact tool locations, purpose, reason, limits and last verification in project `PROJECT.md`. No code, credentials or private prompts.
- Add a newly verified tool with `python {{COMBINE_ROOT}}/tools/registry.py upsert <name> --location <path> --purpose <use> --why <reason>`. Upsert preserves other records and writes atomically.
- Shared `LESSONS.md` contains only verified, sanitized cross-project lessons: environment/version, symptom, cause, safe rule, verification and scope. Project-specific details stay in PROJECT. The main session verifies a lesson before writing it.
- Never overwrite an existing PROJECT, LESSONS or TOOLS with a template. Real memory never enters releases.

## On-demand code graph

For broad code search or when `docs/GRAPH.md` is absent/stale, run from the project root:

```bash
python {{COMBINE_ROOT}}/graph/build.py
```

Then read the bounded `docs/GRAPH.md`. Exact queries:

```bash
python {{COMBINE_ROOT}}/graph/query.py users|deps <file>
python {{COMBINE_ROOT}}/graph/query.py callers|calls|find <name>
```

The graph is approximate: TS/JS/C calls are matched by name. It is built only on demand; no session hook is installed.
