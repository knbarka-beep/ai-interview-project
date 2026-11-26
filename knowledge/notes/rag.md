# Retrieval-augmented generation (RAG)

**Core definition.** RAG is a framework that makes LLM answers more accurate and up to date by first retrieving relevant content from a content store and then generating the answer from that content together with the user's question.

**How it works.**
- Two problems with a plain LLM (the moons anecdote): it answers with no source, and its knowledge can be out of date (Jupiter with 88 moons, when the current answer was Saturn with 146).
- The content store can be open (the internet) or closed (a collection of documents or policies).
- Flow: the user asks; the system retrieves relevant content; the prompt now has three parts: the instruction, the retrieved content and the user's question; then the model generates.
- Up to date: to add new facts you update the data store; you do not retrain the model.
- Sources: the model is told to pay attention to primary source data and can give evidence for its answer, which makes hallucination and data leakage less likely.
- Saying "I don't know": if the store cannot answer, the model should say so instead of inventing something.
- Retrieval is often hybrid search (semantic plus keyword) and returns only the relevant sections, not whole documents.
- Weak spot: if the retriever is poor, the model gets bad grounding, and even answerable questions may go unanswered. So both the retriever and the generator need work.

**Common misconceptions.**
- "RAG retrains the model." No; it changes what is in the context window at inference time.
- "RAG removes hallucinations." It reduces them; answer quality still depends on the retrieved content.

**Business or accounting example.** An internal helpdesk answers "what is our capitalisation threshold for IT equipment?" by retrieving the current accounting policy and quoting it with the section reference. When the policy changes, only the document is updated.

**Sources.**
- What is Retrieval-Augmented Generation?, [00:00] to [02:03] (no source, out of date), [02:03] to [04:08] (content store, retrieve then generate, three-part prompt), [04:08] to [05:10] (updating data, sources), [05:10] to [06:12] ("I don't know", retriever quality)
- Context Engineering vs. Prompt Engineering, [05:06] (hybrid search, relevant sections only)
- Anthropic Academy, Knowledge lesson (retrieval and tools patch knowledge gaps)
