# AI agents

**Core definition.** An AI agent is a compound AI system in which an LLM is put in charge of the control logic: it reasons about a problem, plans, acts through tools, observes the results and adjusts, instead of following a path fixed by a programmer.

**How it works.**
- Shift 1: from monolithic models to compound AI systems. A model alone is limited by its training data and is hard to adapt. Example: "how many vacation days do I have?" fails with a bare model but works when the system gives the model access to the HR database.
- Compound systems are modular: models plus programmatic parts such as output verifiers, query decomposition, database search and tools. RAG is the most common compound AI system.
- Control logic: in most compound systems a human defines the path (always search the vacation database), so an off-topic query (weather) fails.
- Agents put the LLM in charge of the control logic, made possible by better reasoning. Spectrum: "think fast, act as programmed" versus "think slow: plan, act, check, re-plan".
- Three capabilities: reason (plan and reason at each step), act (call tools: web search, database, calculator, code, another model, APIs), and access memory (inner reasoning logs and conversation history for personalisation).
- ReAct (reason plus act): the model plans, acts with a tool, observes the result (perhaps an error), and iterates until a final answer. Example: how many two-ounce sunscreen bottles to bring to Florida (memory for vacation days, weather forecast, public health dosage, maths).
- Sliding scale of autonomy: for narrow, well-defined problems the programmatic route is more efficient (an agent may loop unnecessarily); for complex, varied tasks (for example solving GitHub issues) an agent is worth it. A human stays in the loop in most cases.

**Common misconceptions.**
- "Agents are always better than fixed workflows." For narrow problems, programmatic control is cheaper and more predictable.
- "An agent is just a chatbot." The difference is that it plans and takes actions through tools.

**Business or accounting example.** A month-end close assistant: asked "why is the cash account out of balance?", it plans, queries the bank feed and the ledger (tools), compares them, finds an unrecorded fee and drafts the adjusting entry for a human to approve.

**Sources.**
- What are AI Agents?, [00:00] to [02:07] (monolithic versus compound, vacation example), [02:07] to [04:11] (modularity, RAG as compound system), [04:11] to [06:13] (control logic, LLM in charge, think fast or slow), [06:13] to [08:18] (reason, act, memory, ReAct), [09:20] to [11:24] (sunscreen example, autonomy trade-off, human in the loop)
- Deep Dive into LLMs like ChatGPT (Karpathy), [191:32] to [192:33] (agents doing longer tasks, humans as supervisors)
