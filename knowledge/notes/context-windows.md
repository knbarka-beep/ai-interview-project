# Context windows

**Core definition.** The context window is an LLM's working memory: the maximum number of tokens the model can pay attention to at one time. It sets how long a conversation can run before earlier details are lost.

**How it works.**
- Measured in tokens. A token can be a single character, part of a word, a whole word or a short phrase. A tokenizer converts text into tokens; a rough rule is 1.5 tokens per English word (100 words is about 150 tokens).
- Self-attention relates every token to every other token, so the window size caps how much the model can consider at once.
- The window holds more than the chat itself: the hidden system prompt, attached documents, source code and RAG snippets all take space.
- When a conversation exceeds the window, earlier turns drop out. The model then guesses what came before, which can cause hallucinations.
- Sizes have grown from about 2,000 tokens in early LLMs to 128,000 (IBM Granite 3) and beyond.
- Karpathy: knowledge in the parameters is a vague recollection; what is in the context window is working memory, directly available. Pasting the source text in gives better answers than asking the model to recall it.
- The model does not learn from a conversation; after training its parameters are fixed and only the context changes (in-context learning).

**Challenges of long windows.**
- Compute grows quadratically: doubling the input needs about four times the processing.
- Performance: models do best when relevant information is near the start or end; information in the middle of a long context is used less well (2023 paper).
- Safety: a longer context is a larger attack surface; malicious instructions can be buried deep in the input (jailbreaking).

**Common misconceptions.**
- "Bigger is always better." Larger windows cost more compute and can perform worse on details in the middle.
- "The model remembers past chats." It only sees what is in the current window. The Academy course calls this a cliff, not a gradient: content outside the window is simply gone.

**Business or accounting example.** Pasting a full annual report plus three prior years into one prompt may crowd the window, and the revenue-recognition note in the middle may be overlooked. Better: supply only the relevant notes, near the start or end.

**Sources.**
- What is a Context Window?, [00:00] to [02:09] (working memory, forgetting, hallucination), [03:12] to [05:23] (tokens, tokenizer, 1.5 rule), [07:33] to [08:36] (what fills the window), [08:36] to [10:46] (quadratic compute, lost in the middle, safety)
- Deep Dive into LLMs like ChatGPT (Karpathy), [98:50] to [100:51] (vague recollection versus working memory), [193:34] (no learning at test time)
- Anthropic Academy, Working Memory lesson
