# Fact sheet: O3, context and memory in an agent

## Sources
- [S1] "Effective context engineering for AI agents", Anthropic Engineering - https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (primary)
- [S2] "Context windows", Claude Platform docs, Anthropic - https://platform.claude.com/docs/en/build-with-claude/context-windows
- [S3] "Using the Messages API", Claude Platform docs, Anthropic - https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- [S4] "Memory tool", Claude Platform docs, Anthropic - https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- [S5] "Prompt caching", Claude Platform docs, Anthropic - https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- [S6] "Contextual Retrieval", Anthropic - https://www.anthropic.com/news/contextual-retrieval
- [S7] "Tokens: Tokens count them", OpenAI Help Center - https://help.openai.com/en/articles/4936856-tokens-count-them

## Core facts
- The context window is all the text the model can reference when it generates a response, including that response; it is the model's working memory, separate from its training data. [S2]
- Everything in a request counts toward the context window: the system prompt, every message (including tool results, images and documents), the tool definitions, and the output, including thinking. [S2]
- Each response reports what the request used in its `usage` field, as `input_tokens` and `output_tokens`; the input count is split further when caching is used. [S2][S3]
- Cached input tokens are billed at a fraction of the base input price: a cache read is 0.1 times the base price, a cache write is 1.25 times with the 5-minute lifetime and 2 times with the 1-hour lifetime. [S5]
- Window sizes differ by model: the source lists Claude Haiku 5.5 among the models with a 1M-token window, and says other Claude models have 200k. On Haiku 5.5, prompts over 100,000 tokens cost more. [S2]
- The Messages API is stateless by default: the model keeps nothing between requests, so to continue a conversation the program sends the full history with each request, adding the previous assistant reply and the new user message. [S3]
- A thread feature can keep the conversation server-side in beta, but the source says the application still keeps the whole conversation. [S3]
- As the token count grows, accuracy and recall degrade, which the source calls "context rot"; the degradation is a gradual gradient, not a hard cliff. [S1][S2]
- If the input alone is longer than the window, the API returns a 400 error ("prompt is too long"). [S2]
- Compaction summarizes earlier parts of the conversation, starts a new window with the summary, and is the primary strategy for long-running agentic work. [S1][S2]
- Tool result clearing removes old tool results from history; the source calls it "one of the safest lightest touch forms of compaction". [S1]
- Structured note-taking: the agent writes notes to memory outside the context window and pulls them back in later. [S1]
- Memory tool: the model requests file operations on a directory of files under `/memories`; the application runs each one against its own storage, so the memory persists between sessions and is read back on demand. [S4]
- The memory handler must reject paths outside `/memories` (path traversal protection). [S4]
- Just-in-time retrieval: the agent keeps lightweight identifiers (file paths, stored queries, links) and loads data at runtime with tools. [S1]
- Chunking: documents are split into chunks "usually no more than a few hundred tokens"; embeddings encode meaning for semantic search, and BM25 finds exact words such as identifiers and technical terms. [S6]
- Top-k retrieval adds the top K chunks to the prompt; in the source's tests K=20 performed best of 5, 10 and 20. [S6]
- Retrieval can miss the right chunk: the baseline failure rate (1 minus recall@20) was 5.7%. [S6]
- Prompt caching matches the prefix exactly: tools, then system, then messages, up to the cache-marked block, and a cache hit needs 100 percent identical content. [S5]
- Cached tokens still count toward the context window; caching changes what you pay, not the window size. [S2][S5]
- A token is the unit a model processes text in: "Tokens are the units that OpenAI models use to process text." A token can be a character, part of a word, a whole word, or punctuation. [S7]
- Rule of thumb for English text: "1 token is approximately 4 characters" and "1 token is approximately three-quarters of a word", so 100 tokens is about 75 words; the source calls these "estimates, not exact counts". [S7]
- Token counts vary with the model, its encoding and the language, so the rule of thumb is only an estimate for planning. [S7]

## Common wrong ideas
- The model remembers the last call - It is stateless; the program must resend the history each step. [S3]
- A bigger window is always better - Recall degrades as tokens grow, so curating what is in context matters as much as its size. [S2]
- Cached tokens do not count toward the window - They do; caching lowers their price. [S2][S5]
- Retrieval always finds the passage - It can miss it, so the answer needs checking against the source text. [S6]
- Memory lives inside the model - It lives in the application's storage; the model reads it only through tool calls. [S4]
- The window cuts text off silently - Input that alone is too long gets a 400 error; on Claude 4.5 and newer, if generation reaches the limit, it stops with stop reason `model_context_window_exceeded`. [S2]
- A token is one word - A token can be a character, part of a word, or a whole word; for English, 1 token is about 4 characters or about three-quarters of a word. [S7]

## Exact wording to keep
- Context engineering: "the set of strategies for curating and maintaining the optimal set of tokens". [S1]
- Five techniques named in S1: compaction, tool result clearing, structured note-taking, sub-agent architectures, just-in-time retrieval. [S1]
- Context rot: "as the number of tokens in the context window increases, the model's ability to accurately recall information from that context decreases". [S1]
- Stateless: "By default, the Messages API is stateless, so you send the full conversation history with each request." [S3]
- Memory: "Memory lives entirely in your application." [S4]
- Token rule of thumb: "1 token is approximately 4 characters." and "1 token is approximately three-quarters of a word." [S7]

## Not covered by the sources
- A plain definition of a token (roughly how many characters or words) and token-count estimates for English text; only the token counting API is named, not described.
- Dollar prices per token; the sources give only multipliers, not current prices.
- A vendor-neutral, non-Anthropic source: a university RAG page returned binary PDF data, and a tutorial page had moved, so every source here is from one vendor.
- Overlap sizes and chunk-size guidance beyond "a few hundred tokens".
- How much accuracy is lost in summarizing or compaction; S1 gives no number.
