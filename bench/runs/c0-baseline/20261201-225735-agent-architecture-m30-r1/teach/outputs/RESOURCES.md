# Agent architecture Resources

## Knowledge

- [Effective context engineering for AI agents (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite budget, tool results, compaction, note-taking, just-in-time retrieval. Use for: what to keep in context and how to keep it small.
- [Claude docs: context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official description of the window. Use for: limits and how a growing window behaves.
- [Claude docs: memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory run by the application. Use for: designing notes between sessions.
- [Anthropic: Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, keyword plus meaning search, and when to skip retrieval. Use for: the manual search design.
- [Anthropic: context management](https://www.anthropic.com/news/context-management)
  Clearing old tool results with the memory tool. Use for: long-running requests.

## Wisdom (Communities)

- [Hacker News discussion of the context engineering post](https://news.ycombinator.com/item?id=45418251)
  Practitioners debating tradeoffs. Use for: preparing for design-review questions.
- Local: the senior design team and course instructors. Use for: testing the design on a real manual.

## Gaps

- No source yet on measuring retrieval quality for a small manual set.
