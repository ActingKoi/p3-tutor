# Fact sheet: O3, explain context and memory in an agent

## Sources
- [S1] "Effective context engineering for AI agents", Anthropic Engineering - https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (primary)
- [S2] "Context windows", Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/context-windows
- [S3] "Memory tool", Claude Platform Docs - https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- [S4] "Using the Messages API", Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- [S5] "Prompt caching", Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- [S6] "Contextual Retrieval", Anthropic Engineering - https://www.anthropic.com/engineering/contextual-retrieval
- [S7] "Glossary", Claude Platform Docs - https://platform.claude.com/docs/en/about-claude/glossary
- [S8] "Compaction overview", Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/compaction

## Core facts
- A token is the smallest unit a model reads and writes; it can be a word, part of a word, a character or a byte. [S7]
- The context window is all the text the model can reference when generating a response, including the response itself; it is working memory, not training data. [S2] [S7]
- Everything in a request counts toward the window: system prompt, every message (tool results included), tool definitions, and the output including thinking. [S2]
- The Messages API is stateless by default, so the program resends the full history with each request. [S4]
- Previous turns are preserved completely, so each turn's input includes all earlier history plus the new message. [S2]
- If the input alone exceeds the window, the API returns a 400 "prompt is too long" error. [S2]
- Context rot: as token count grows, accuracy and recall degrade. [S2] [S1]
- Compaction summarizes older turns into a summary that Claude writes on the server. [S8]
- Structured note-taking: the agent writes notes to memory outside the context window. [S1]
- Just-in-time retrieval: the agent keeps lightweight identifiers (file paths, stored queries, links) and loads data at runtime with tools. [S1]
- The memory tool is client-side: Claude requests operations on files under `/memories`, and the application runs them. [S3]
- RAG chunks a knowledge base into pieces of usually a few hundred tokens, embeds them, and at runtime adds the most similar chunks to the prompt. [S6]
- Retrieval happens at runtime and the model does not necessarily retrieve the data itself. [S7]
- A knowledge base under 200,000 tokens (about 500 pages) can go whole into the prompt, per the RAG post. [S6]
- Input tokens are billed on every request. [S2] [S5]
- A cached prefix still counts toward the window; caching changes the price, not the count. [S2]
- Cache reads cost 0.1 times the base input price; cache writes cost 1.25 times with the default 5-minute lifetime. [S5]
- Claude Haiku 5.5 has a 1M-token window, but prompts over 100,000 tokens cost more on that model. [S2]

## Common wrong ideas
- The model remembers the conversation between calls - The API is stateless; the program must resend the history. [S4]
- A bigger window removes the need to manage context - More context is not automatically better; recall degrades. [S2]
- Memory carries over between sessions automatically - Nothing persists unless the program stores it. [S3]
- Claude writes to memory by itself - Claude requests memory operations; the application carries them out. [S3]
- Cached tokens are free of the window - They are cheaper but still count toward it. [S2] [S5]
- The context window is the training data - It is working memory for one request. [S7]
- Compaction just deletes old messages - It replaces them with a summary. [S8]
- With RAG the model searches the knowledge base itself - The program retrieves chunks and puts them in the prompt. [S7]

## Exact wording to keep
- "all the text a language model can reference when generating a response, including the response itself" [S2]
- "working memory" (the context window) [S2] [S7]
- "As token count grows, accuracy and recall degrade, a phenomenon known as *context rot*." [S2]
- "By default, the Messages API is stateless, so you send the full conversation history with each request." [S4]
- "Claude requests file operations, and your application runs them." [S3]
- "Cache read tokens are 0.1 times the base input tokens price." [S5]
- Three long-task strategies named in S1: compaction, structured note-taking, and sub-agents with "clean context windows." [S1]

## Not covered by the sources
- Exact per-token prices; the pricing page was not read.
- How to choose chunk size or an embedding model for machine manuals.
- How to trim history yourself when the window fills; S8 covers only server-side compaction, and it is beta for Claude 4.6 and later. [S8]
- Storing per-student status in a database; S3 mentions database keys only as one storage option.
- The 200,000-token figure in S6 is from an older post and was not re-checked against current window sizes.
