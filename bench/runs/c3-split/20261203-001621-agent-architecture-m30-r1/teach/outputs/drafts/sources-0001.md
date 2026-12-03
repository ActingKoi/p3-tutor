# Fact sheet: O3, context and memory in an agent

## Sources
- [S1] "Effective context engineering for AI agents", Anthropic Engineering - https://anthropic.com/engineering/effective-context-engineering-for-ai-agents (primary)
- [S2] "Context windows", Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/context-windows
- [S3] "Using the Messages API", Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- [S4] "Memory tool", Claude Platform Docs - https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- [S5] "Introducing Contextual Retrieval", Anthropic Engineering - https://www.anthropic.com/engineering/contextual-retrieval
- [S6] "Prompt caching", Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/prompt-caching

## Core facts
- Context is "the set of tokens included when sampling from a large-language model (LLM)." [S1]
- The context window is "all the text a language model can reference when generating a response, including the response itself." [S2]
- Everything in a request counts toward the window: system prompt, every message (tool results included), tool definitions, and the output including thinking. [S2]
- The Messages API is stateless, so the caller resends the whole conversation with each request. [S3]
- Each model call in an agent loop therefore carries the transcript so far, which grows at every step. [S2, S3]
- Context is "a finite resource with diminishing marginal returns." [S1]
- As tokens grow, recall degrades (context rot), so the goal is "the smallest possible set of high-signal tokens." [S1, S2]
- Prompt caching bills cache reads at 0.1 times base input price, 5-minute cache writes at 1.25 times, and 1-hour writes at 2 times (default models). [S6]
- Cached tokens still occupy the window; caching changes the price, not whether they count. [S2]
- An input larger than the window fails with a 400 "prompt is too long" error. [S2]
- Claude Haiku 5.5 has a 1M-token window; on that model, prompts over 100,000 tokens cost more. [S2]
- Agents can keep "lightweight identifiers (file paths, stored queries, web links, etc.)" and load data "at runtime using tools." [S1]
- Agentic memory: the agent "regularly writes notes" that are "persisted to memory outside of the context window" and "pulled back into the context window at later times." [S1]
- The memory tool is client-side: Claude requests file operations and your application runs them, so memory "lives entirely in your application." [S4]
- The memory tool has six commands: view, create, str_replace, insert, delete, rename, all restricted to the /memories directory. [S4]
- A later conversation continues from the same memory when it sends the same tools entry and the handler serves the same store. [S4]
- Retrieval pipeline: split the corpus into chunks "usually no more than a few hundred tokens," embed them, run BM25 lexical search, take the top-K chunks, and add them to the prompt. [S5]
- In Anthropic's tests, 20 chunks performed best of 5, 10 and 20. [S5]
- Contextual Embeddings plus Contextual BM25 cut top-20 retrieval failures from 5.7% to 2.9% (49%) in Anthropic's test set. [S5]
- Compaction means "summarizing its contents, and reinitiating a new context window with the summary." [S1]
- Tool result clearing is "one of the safest lightest touch forms of compaction." [S1]

## Common wrong ideas
- The model remembers earlier turns on its own - It does not; the caller must resend the history. [S3]
- A bigger window means paste everything and answer better - Recall degrades as tokens grow, so curate what goes in. [S1, S2]
- Only the user's question counts - Tool definitions, system prompt, tool results and thinking all count. [S2]
- Memory files are the context window - Memory files persist outside the window and are read back only when needed. [S1, S4]
- Cached tokens don't count - They are cheaper to read but still fill the window. [S6, S2]
- Retrieval means loading the whole manual - Retrieval selects a few top chunks per question. [S5]

## Exact wording to keep
- Stateless rule: "By default, the Messages API is stateless, so you send the full conversation history with each request." [S3]
- Three long-horizon techniques: "compaction, structured note-taking, and multi-agent architectures." [S1]
- Memory commands and root: six commands (view, create, str_replace, insert, delete, rename); root path "/memories". [S4]
- Chunk size: "usually no more than a few hundred tokens." [S5]

## Not covered by the sources
- Chunk size, overlap and top-K for a short manual corpus; S5 gives only "a few hundred tokens" and top-20 from Anthropic's own test.
- The makerspace cost per request; no source gives a worked budget.
- Current per-token prices for Haiku 5.5 or other models; the pricing page was not opened.
- Code for trimming the transcript (sliding window); S2 says only that chat apps trim first-in-first-out.
- Choice of embedding model and vector store.
- Server-side compaction for the learner's model; S2 calls it beta for Claude 4.6 and later.
