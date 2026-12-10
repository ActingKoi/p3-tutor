# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents", Anthropic Engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary read for context and memory in agents: context rot, compaction, tool result clearing, structured note-taking, just-in-time retrieval. Use for: O3 (context and memory).
- [Docs: "Context windows", Claude Platform](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, window sizes by model, what happens on overflow. Use for: token and window mechanics.
- [Docs: "Using the Messages API", Claude Platform](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Shows the API is stateless and the program resends history each request. Use for: how multi-turn state works.
- [Docs: "Memory tool", Claude Platform](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Memory as files the application stores and the model reads back through tools; includes path-safety rules. Use for: memory between sessions.
- [Docs: "Prompt caching", Claude Platform](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Caching prices, lifetimes and exact-prefix matching. Use for: cost reduction only when repeated prefixes are large.
- [Article: "Contextual Retrieval", Anthropic](https://www.anthropic.com/news/contextual-retrieval)
  Chunking, embeddings vs BM25, top-k retrieval numbers and the baseline miss rate. Use for: retrieval over long manuals.
- [Help article: "Tokens: Tokens count them", OpenAI Help Center](https://help.openai.com/en/articles/4936856-tokens-count-them)
  Plain definition of a token and the rule of thumb for English (about 4 characters or three-quarters of a word per token), with the caveat that counts vary by model. Use for: estimating token counts and what a token is.

## Gaps

- No vendor-neutral, non-Anthropic source read yet for context and retrieval basics (a university RAG course page returned unreadable PDF data; a tutorial page had moved).
