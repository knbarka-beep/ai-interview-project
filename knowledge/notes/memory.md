# Memory (the four types of agent memory)

**Core definition.** Agent memory is how an AI agent keeps and uses information beyond a single model call. The CoALA framework (Cognitive Architectures for Language Agents, Princeton) names four types, mirroring human memory: working, semantic, procedural and episodic.

**How it works.**
1. Working memory: the context window. Everything the agent sees right now: current conversation, system instructions, loaded files. Like RAM: fast and immediately available, but volatile (gone when the session ends) and limited (even one million tokens has a ceiling, and performance degrades for content buried in the middle). Every chatbot has this.
2. Semantic memory: the knowledge base of facts, rules, conventions and documentation. Academic literature describes vector databases or knowledge graphs, but in many production systems it is simply Markdown files. Example: Claude Code's CLAUDE.md in the project root (architecture, coding conventions, build commands, what not to do), loaded at the start of every session. Without it the agent repeats the same mistakes.
3. Procedural memory: how to do things. Implemented with agent skills (SKILL.md) and progressive disclosure: only names and descriptions (about 100 tokens per skill) sit in context until a task matches; then the full instructions and resources load. Unlike semantic memory, it is not always present in context.
4. Episodic memory: a record of past interactions and decisions and what was learned. Naive version: save every transcript and search it (often not useful). Production version: distilled notes the agent decides are worth keeping ("last time the auth bug was in the middleware layer"). This is where memory starts to look like learning, and it is the hardest to get right: what to delete, when information becomes obsolete. Forgetting is an engineering problem.
- Not every agent needs all four: a simple reflex agent (thermostat, routing bot) needs only working memory; a password-reset support agent needs working plus procedural; a coding agent needs all four.
- Memory is what separates a chatbot (gives a response) from an agent (gives a response shaped by persistent knowledge and accumulated experience).
- The model itself does not learn between sessions; its weights are fixed after training (Karpathy). All of the above is memory built around the model.

**Common misconceptions.**
- "The context window is the agent's memory." It is only working memory, and it is volatile.
- "More memory is always better." Storing everything adds noise; distillation and deletion matter.

**Business or accounting example.** An audit assistant: working memory holds the current client file; semantic memory holds the firm's audit methodology (a Markdown file); procedural memory holds a "bank confirmation" skill; episodic memory notes that last year this client's inventory count had cut-off errors.

**Sources.**
- The Four Types of Memory Every AI Agent Needs, [00:00] to [02:09] (human analogy, CoALA), [02:09] to [03:13] (working memory, RAM), [03:13] to [04:17] (semantic memory, CLAUDE.md), [04:17] to [06:20] (procedural memory, skills), [06:20] to [08:32] (episodic memory, forgetting), [08:32] to [09:35] (which agents need which)
- Context Engineering vs. Prompt Engineering, [04:06] (short-term and long-term memory)
- Deep Dive into LLMs like ChatGPT (Karpathy), [193:34] (no learning at test time)
