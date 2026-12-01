# Agent architecture Resources

## Knowledge

- [Anthropic Engineering: "Effective context engineering for AI agents"](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on context as a limited resource, just-in-time retrieval, structured notes and sub-agents. Use for: deciding what goes in context, retrieval strategy, long tasks.
- [Claude docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official description of the window, how turns accumulate and limits. Use for: exact limits and behaviour at the limit (model sizes change, so check the live page).
- [Claude docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  How an agent keeps notes in a /memories directory that the application stores. Use for: designing memory across sessions.

## Wisdom (Communities)

- [Hacker News thread on the context engineering post](https://news.ycombinator.com/item?id=45418251)
  Practitioners discussing and disputing the details. Use for: a sceptical read on claims; not a source of facts.
- Local: the makerspace staff
  Use for: collecting the real questions students ask, to test retrieval.

## Gaps

- A high-trust, beginner-level source on retrieval search (keyword versus embedding) and how to test it.
