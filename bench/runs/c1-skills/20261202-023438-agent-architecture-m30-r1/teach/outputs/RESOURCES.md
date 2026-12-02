# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, note-taking, sub-agents. Use for: what to keep in context, retrieval timing, long-running tasks.
- [Docs: Memory tool (Claude Platform)](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based, client-side memory in a /memories directory. Use for: how to save notes between sessions.
- [Blog: "Managing context on the Claude Developer Platform" (Anthropic)](https://claude.com/blog/context-management)
  Context editing plus the memory tool, with Anthropic's internal evaluation numbers. Use for: clearing stale tool results.
- [Docs: Working with messages (Claude Platform)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  States that the Messages API is stateless and the full history is resent. Use for: why each call carries the whole transcript.

## Wisdom (Communities)

- None added yet. Your own design review is the first place to test this.

## Gaps

- A high-trust, moderated community for building agents; to find in a later session.
