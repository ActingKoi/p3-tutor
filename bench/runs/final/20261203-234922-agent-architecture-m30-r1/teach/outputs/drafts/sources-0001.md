# Fact sheet: O3, context and memory in an agent

## Sources
- [S1] Effective context engineering for AI agents, Anthropic Engineering - https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents (primary)
- [S2] Understanding the context window, Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/context-windows
- [S3] Prompt caching, Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- [S4] Memory tool, Claude Platform Docs - https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool
- [S5] Glossary, Claude Platform Docs - https://platform.claude.com/docs/en/about-claude/glossary
- [S6] Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, Lewis et al., NeurIPS 2020 - https://arxiv.org/abs/2005.11401
- [S7] Compaction overview, Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/compaction
- [S8] Context editing, Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/context-editing
- [S9] Contextual Retrieval, Anthropic - https://www.anthropic.com/news/contextual-retrieval
- [S10] Embeddings, Claude Platform Docs - https://platform.claude.com/docs/en/build-with-claude/embeddings

## Core facts
- A token is the smallest unit a model reads and writes; it can be a word, part of a word, a character or a byte, so token counts are not word counts. [S5]
- The context window is all the text the model can reference for one response, including that response. [S2]
- Everything in a request counts toward the window: system prompt, every message including tool results, tool definitions, and the output with any extended thinking. [S2]
- Each turn's input holds all previous history plus the new message, so the whole transcript is sent again on every model call. [S2]
- Memory lives in your application, not in the model: Claude only requests memory operations, and your code runs them. [S4]
- Cache reads cost 0.1 times the base input price; 5-minute cache writes cost 1.25 times; breakpoints are free. [S3]
- Caching changes what you pay, not whether tokens count: cached prefixes still fill the window. [S2]
- A cache hit needs an identical prefix (tools, then system, then messages); any change at a level invalidates that level and everything after it. [S3]
- Context rot: as token count grows, accuracy and recall degrade. [S2]
- If the input alone exceeds the window, the API returns a 400 invalid_request_error ("prompt is too long"). [S2]
- Three long-horizon techniques: compaction, structured note-taking, and sub-agent architectures. [S1]
- Compaction summarizes older turns on the server (beta). [S7]
- Context editing clears old tool results once the prompt passes a trigger (default 100,000 input tokens); the client keeps the full history (beta). [S8]
- Structured note-taking: the agent writes notes outside the window and reloads them later, e.g. a NOTES.md file. [S1]
- Memory tool: Claude checks its /memories directory before a task and reads files on demand; your handler maps /memories onto storage such as a per-user directory or database keys. [S4]
- Just-in-time retrieval: keep identifiers (file paths, queries, links) and load data with tools as needed, rather than pre-loading. [S1]
- RAG: documents are split into chunks, usually no more than a few hundred tokens; an embedding model turns each chunk into a vector; the top-K chunks go into the prompt. [S9]
- Original RAG pairs a pre-trained seq2seq generator (parametric memory) with a dense vector index of Wikipedia (non-parametric memory) searched by a neural retriever. [S6]
- Haiku 5.5 has a 1M-token window, but prompts over 100,000 tokens cost more on it. [S2]

## Common wrong ideas
- The model remembers the last call - every call resends the full transcript, and the model holds nothing between calls. [S2]
- A bigger window means better answers - context rot means curating what goes in matters as much as size. [S2]
- The context window is memory across sessions - it is working memory for one request; storage across sessions is yours to build. [S5][S4]
- Caching makes tokens free of window space - cached tokens still count toward the window. [S2]
- The model always knows its remaining room - only Sonnet 4.5 and Haiku 4.5 get automatic budget tags. [S2]
- RAG hands the model the whole manual - it fetches only the top-K relevant chunks. [S9]
- Compaction is memory - compaction summarizes what is in context; memory files survive outside it. [S4]

## Exact wording to keep
- "The 'context window' refers to all the text a language model can reference when generating a response, including the response itself." [S2]
- "Context, therefore, must be treated as a finite resource with diminishing marginal returns." [S1]
- "the smallest set of high-signal tokens that maximize the likelihood of your desired outcome" [S1]
- Three techniques: "compaction, structured note-taking, and multi-agent architectures" [S1]
- "Memory lives entirely in your application." [S4]
- "Tokens are the smallest individual units of a language model, and can correspond to words, subwords, characters, or even bytes" [S5]
- "Anthropic does not offer its own embedding model." [S10]

## Not covered by the sources
- Uncertain: the S1 quotes came through a summarizing fetch, not a verbatim read. Check them against the page before quoting on slides.
- Uncertain: the S6 wording is from the abstract via a fetch summary; the paper only calls updating world knowledge an open problem.
- No source on truncating old turns in your own loop; only a claude.ai footnote mentions first-in-first-out.
- No source on storing per-student training status (database design, privacy).
- No Haiku 5.5 per-token prices; the pricing page was not opened.
- No chunk-size guidance for machine manuals; "a few hundred tokens" is one blog's general rule.
- Compaction and context editing are beta; their parameters may change.
