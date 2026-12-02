# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic Engineering)](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source on what goes in an agent's context, context rot, just-in-time retrieval, compaction and note-taking. Use for: any decision about what the assistant keeps in context versus saves or retrieves.
- [Docs: "Context windows" (Claude Platform docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Official definition of the context window, what counts toward it, context rot, and what happens when it fills. Use for: token counting and cost questions.
- [Survey: "Retrieval-Augmented Generation for Natural Language Processing: A Survey" (arXiv 2407.13193)](https://arxiv.org/pdf/2407.13193)
  Academic overview of retrieval, chunking and embeddings. Use for: going deeper on how manual search works; not needed for the first design review.

## Wisdom (Communities)

- Local: the senior design team and course instructor
  Use for: critique of the context, retrieval and notes design before the design review. No external community has been vetted yet.

## Gaps

- A vetted, moderated community for agent builders.
- A beginner-level hands-on tutorial on retrieval over a small set of documents in Python.
