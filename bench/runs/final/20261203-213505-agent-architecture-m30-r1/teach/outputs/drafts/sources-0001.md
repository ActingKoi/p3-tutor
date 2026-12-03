# Fact sheet: O3, context and memory in an agent

## Sources
- [S1] Effective context engineering for AI agents, Anthropic - https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (primary)
- [S2] Understanding the context window, Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/context-windows
- [S3] Using the Messages API, Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- [S4] Memory tool, Claude Platform Docs - https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- [S5] Context editing, Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/context-editing
- [S6] Contextual Retrieval, Anthropic - https://www.anthropic.com/engineering/contextual-retrieval
- [S7] Prompt caching, Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- [S8] Glossary (token, RAG), Claude Platform Docs - https://platform.claude.com/docs/en/resources/glossary
- [S9] Embeddings, Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/embeddings

## Core facts
- A token is one of the smallest units a model reads and writes; it can be a word, part of a word, a character or a byte. [S8]
- The context window is the text the model can reference when generating a response, including the response itself; it is the model's "working memory," not its training data. [S2]
- The window holds the conversation history plus the new output; a request whose input alone is too long gets a 400 "prompt is too long" error. [S2]
- Everything in a request counts toward the window: system prompt, every message including tool results, tool definitions, and output. [S2]
- The Messages API is stateless: "By default, the Messages API is stateless, so you send the full conversation history with each request." [S3]
- Each loop step appends the reply and the tool result to `messages` and resends the list, so context grows with every step. [S3, S2]
- "Context, therefore, must be treated as a finite resource with diminishing marginal returns." [S1]
- Context rot: as tokens in the window increase, the model's ability to accurately recall information decreases. [S1, S2]
- Goal: "finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome." [S1]
- Cache pricing: a 5-minute cache write costs 1.25 times the base input price, a 1-hour write 2 times, and a cache read 0.1 times. [S7]
- Cached prefixes still occupy the window; caching changes what you pay, not whether the tokens count. [S5]
- Tool result clearing: the API replaces the oldest cleared tool results "with placeholder text indicating to Claude that it was removed." [S5]
- Compaction: summarize a conversation nearing the window limit, then "reinitiat[e] a new context window with the summary." [S1]
- Structured note-taking (agentic memory): the agent "regularly writes notes persisted to memory outside of the context window," and "These notes get pulled back into the context window at later times." [S1]
- Memory tool: Claude's files live under `/memories`; the application runs each file operation. The `/memories` path "is a prefix that your handler maps onto real storage, such as a per-user directory or keys in a database." [S4]
- Just-in-time retrieval: keep "lightweight identifiers (file paths, stored queries, web links, etc.)" and "dynamically load data into context at runtime using tools." [S1]
- RAG: the model is augmented with "an external knowledge base or a set of documents that is passed into the context window"; relevant information is retrieved at runtime and passed with the query. [S8]
- Chunks are "usually no more than a few hundred tokens"; chunk embeddings are stored and searched by semantic similarity. [S6]
- Contextual Retrieval prepends "chunk-specific explanatory context to each chunk before embedding"; top-20-chunk failure fell from 5.7% to 2.9% with contextual embeddings plus contextual BM25. [S6]
- Passing the top-20 chunks beat top-10 or top-5, but more chunks can distract the model. [S6]

## Common wrong ideas
- The model remembers earlier calls - Each call is stateless; the program must resend the history or the notes it needs. [S3]
- A bigger window gives better answers - More tokens reduce recall (context rot), so curate what goes in. [S1]
- Cached tokens are free or don't count - Caching lowers the price of a repeated prefix; the tokens still count toward the window. [S5, S7]
- Memory is the context window - Memory files sit outside the window and are read back on demand. [S1, S4]
- The model searches the manual itself - In RAG the program retrieves chunks and passes them in; the model does not necessarily retrieve by itself. [S8]
- Anthropic supplies embeddings - Anthropic offers no embedding model of its own; its docs name Voyage AI as one provider. [S9]

## Exact wording to keep
- Three named techniques for long tasks: compaction, structured note-taking (agentic memory), and sub-agent architectures. [S1]
- Context editing defaults: trigger at 100,000 input tokens; keep the 3 most recent tool uses. [S5]
- Newer Claude tokenizers produce "approximately 30 percent more tokens for the same text than earlier models." [S8]

## Not covered by the sources
- No source I opened names "trimming" (dropping the oldest messages) as an agent technique; the only mention is that chat interfaces manage the window "on a rolling 'first in, first out' basis." [S2]
- No source gives a numeric context-rot threshold, or a chunk size or top-K for machine manuals beyond the one experiment in [S6].
- No source covers storing structured per-student training status; a database written and read by code is the usual choice, but that is not sourced here.
- No OpenAI or other non-Anthropic RAG guide was opened; the RAG facts rest on Anthropic pages.
