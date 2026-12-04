# Agent architecture Resources

## Knowledge

- [Effective context engineering for AI agents, Anthropic Engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on what goes into context, context rot, compaction, structured note-taking and just-in-time retrieval. Use for: context and memory concepts (lesson 0001).
- [Understanding the context window, Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of the context window, what counts toward it, and overflow errors. Use for: tokens and the window, what is resent each call.
- [Prompt caching, Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
  Official cache prefix rules and price multipliers. Use for: cost per request.
- [Memory tool, Claude Platform Docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Official client-side memory files pattern, path-safety rules and multisession pattern. Use for: memory between sessions.
- [Glossary, Claude Platform Docs](https://platform.claude.com/docs/en/about-claude/glossary)
  Short official definitions of token, context window and RAG. Use for: vocabulary.
- [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (Lewis et al., 2020)](https://arxiv.org/abs/2005.11401)
  The original RAG paper (NeurIPS 2020). Use for: where retrieval-augmented generation comes from.
- [Compaction overview, Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/compaction)
  Official summary of server-side compaction (beta). Use for: what happens when context fills.
- [Context editing, Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/context-editing)
  Official tool result and thinking block clearing (beta). Use for: clearing old content without summarizing.
- [Contextual Retrieval, Anthropic](https://www.anthropic.com/news/contextual-retrieval)
  Anthropic write-up of chunking, embeddings, BM25 and top-K retrieval, with failure-rate numbers. Use for: RAG pipeline design.
- [Embeddings, Claude Platform Docs](https://platform.claude.com/docs/en/build-with-claude/embeddings)
  Official note that Anthropic has no embedding model of its own and lists Voyage AI options. Use for: choosing an embedding provider.

## Wisdom (Communities)

(none yet)

## Gaps

- No source yet on truncation policy for an API loop that must drop old turns.
- No source yet on storing structured per-user records (such as training status) alongside a model.
- No source yet on chunk sizing for long machine manuals.
- No current Haiku 5.5 price sheet opened.
