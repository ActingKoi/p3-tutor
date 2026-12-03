# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents", Anthropic Engineering](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Defines context as tokens, context as a finite resource, context rot, just-in-time retrieval, note-taking memory and compaction. Use for: what the context window is and how agents manage it over long tasks.
- [Docs: "Context windows", Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, context rot, overflow errors and per-model window sizes. Use for: token limits and what fills the window.
- [Docs: "Using the Messages API", Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  States the Messages API is stateless and the full history is resent each request. Use for: why each agent step carries the transcript.
- [Docs: "Memory tool", Claude Platform Docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Client-side file memory under /memories: commands, path-traversal rules and multi-session pattern. Use for: designing memory files that persist between sessions.
- [Article: "Introducing Contextual Retrieval", Anthropic Engineering](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings, BM25, top-K and rank fusion for retrieval, with failure-rate measurements. Use for: retrieval over long manuals.
- [Docs: "Prompt caching", Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Cache write and read multipliers, TTLs and prefix order. Use for: cost per request when the same manual text is resent.

## Wisdom (Communities)

## Gaps

- Per-token prices for the cheapest current model, and a worked cost-per-request example for a small budget.
- Code-level guidance on trimming or summarizing a transcript in a custom loop (sources cover server-side compaction only).
- Practical chunk sizes and top-K for a small set of equipment manuals.
