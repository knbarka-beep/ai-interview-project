# Prompt engineering versus context engineering

**Core definition.** Prompt engineering is the craft of wording the input text itself: instructions, examples and formatting cues that steer the model. Context engineering is the broader, system-level discipline of programmatically assembling everything the LLM sees at inference time: prompts, but also retrieved documents, memory, state and tools.

**How it works.**
- Agent Graeme example: "book a hotel in Paris for the DevOps conference" books Paris, Kentucky. Better prompting (be specific) or better context (a tool to check the calendar or look up the conference) would fix it. The second booking (900 euros a night at the Ritz) fails because the company travel policy was never put in the context.
- Prompt engineering techniques:
  - Role assignment: "you are a senior Python developer reviewing code for security vulnerabilities".
  - Few-shot examples: 2 or 3 input and output pairs to show the exact format (show, don't just tell).
  - Chain of thought: "let's think step by step"; popular before reasoning models trained with reinforcement learning.
  - Constraint setting: "limit to 100 words", "only use information from the provided context".
- Context engineering components:
  - Memory: short-term (summarising long conversations to fit the window) and long-term (vector databases with preferences and past trips).
  - State management: where are we in a multi-step task (did the flight booking succeed?).
  - RAG: hybrid search returning only the relevant parts of a policy.
  - Tools: interfaces and tool descriptions that say what a tool does, when to use it and its constraints.
  - Dynamic prompts: a static template filled at runtime with state, memory and retrievals; the final prompt may be 80% dynamic content and 20% static instructions.
- Summary line from the video: prompt engineering gives better questions; context engineering gives better systems.

**Common misconceptions.**
- "Context engineering replaces prompt engineering." Prompt engineering is part of context engineering.
- "A clever prompt can fix missing information." If the policy or data is not in the context, no wording will make the model know it.

**Business or accounting example.** An accounts-payable agent is given a role prompt (careful AP clerk), the company's approval matrix (retrieved), the vendor's history (memory) and a tool to query the ERP system. The prompt wording is maybe 20% of what makes it work.

**Sources.**
- Context Engineering vs. Prompt Engineering, [00:00] to [02:00] (definitions, Agent Graeme), [02:00] to [04:06] (role, few-shot, chain of thought, constraints), [04:06] to [06:06] (memory, state, RAG), [06:06] to [07:09] (tools, dynamic prompts, 80/20)
- Anthropic Academy, Steerability lesson
