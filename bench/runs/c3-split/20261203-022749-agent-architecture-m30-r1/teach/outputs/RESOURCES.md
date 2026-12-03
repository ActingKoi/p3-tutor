# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents", Anthropic Engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context rot, just-in-time retrieval, compaction, structured note-taking and sub-agents. Use for: what goes in an agent's context and what it keeps outside it.
- [Docs: "Context windows", Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, overflow errors, and the 1M-token window with its Haiku 5.5 pricing note. Use for: sizing and cost of a request.
- [Docs: "Using the Messages API", Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  The API is stateless by default; the client resends history. Use for: how multi-turn requests are built.
- [Docs: "Memory tool", Claude Platform Docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Client-side file memory under /memories, its six commands, and path-traversal rules. Use for: persistence between sessions.
- [Docs: "Prompt caching", Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Exact prefix matching, cache write and read multipliers, and TTL. Use for: cutting input cost on repeated prompts.
- [Article: "Contextual Retrieval", Anthropic Engineering](https://www.anthropic.com/engineering/contextual-retrieval)
  Standard RAG pipeline (chunk, embed, retrieve, add to prompt) and the 200,000-token rule of thumb, dated. Use for: retrieval versus putting everything in context.
- [Docs: "Glossary", Claude Platform Docs](https://platform.claude.com/docs/en/about-claude/glossary)
  Short definitions of token, context window and RAG. Use for: exact vocabulary.
- [Docs: "Compaction overview", Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/compaction)
  Server-side summarization of older turns; beta for Claude 4.6 and later. Use for: what happens when the context fills.

## Gaps

- Current per-token prices for each model (the pricing page is not yet read).
- A source on chunking and embedding long machine manuals for retrieval, beyond the RAG overview.
- A source on storing per-user state (such as training status) in a database alongside an agent.
