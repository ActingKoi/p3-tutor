# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" by Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Covers context as a finite resource, context rot, compaction, structured note-taking, just-in-time retrieval and clearing tool results. Use for: what goes into an agent's context and how to keep it small.
- [Docs: "Understanding the context window" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Defines the context window, what counts toward it, and overflow behaviour. Use for: token limits and the input-plus-output budget.
- [Docs: "Using the Messages API" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  States that the API is stateless and the full history is sent each request. Use for: how multi-turn loops send history.
- [Docs: "Memory tool" (Claude Platform Docs)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Client-side file memory under `/memories`, handler rules and path safety. Use for: memory between sessions and the multisession pattern.
- [Docs: "Context editing" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-editing)
  Tool result clearing strategy and its options. Use for: clearing old tool results to save context.
- [Article: "Contextual Retrieval" by Anthropic](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings, BM25, reranking, and retrieval failure-rate results. Use for: RAG over long manuals.
- [Docs: "Prompt caching" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Cache write and read prices, lifetime and minimum length. Use for: cost per request with repeated prefixes.
- [Docs: "Glossary" (Claude Platform Docs)](https://platform.claude.com/docs/en/resources/glossary)
  Short definitions of token, context window, RAG and tokenizer changes. Use for: exact definitions to quote.
- [Docs: "Embeddings" (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/embeddings)
  Explains that Anthropic offers no embedding model and points to Voyage AI. Use for: choosing an embedding provider and similarity search.

## Gaps

- No high-trust source yet on trimming or sliding-window message management as an agent technique.
- No non-Anthropic RAG guide (for example a university or textbook chapter on chunking and vector search) has been opened.
- No source on storing structured per-user state (such as training status) alongside an agent.
