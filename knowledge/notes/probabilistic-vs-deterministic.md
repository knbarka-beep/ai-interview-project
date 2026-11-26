# Probabilistic versus deterministic outcomes (AI agents versus business rules)

**Core definition.** A deterministic system always gives the same output for the same input: the output is a fixed function of the input. A business rules engine is deterministic. An AI agent built on an LLM is probabilistic: it samples from a probability distribution over possible responses, so the same request run twice can give different answers.

**How it works.**
- Business rule: explicit conditions plus an action, written by a person. Example: IF the order is under 30 days old AND not marked final sale THEN approve the refund. Simple boolean logic, no guesswork.
- AI agent: given a goal, context (customer, policy, order history) and tools, it works out the steps itself. "Approve" may be the most likely output, but "deny" still has some probability.
- Use rules when the decision is well defined in advance and inputs are structured: refund policy, loan eligibility, insurance pricing tiers. Advantages: the rule that fired is also the explanation (good for audits), each branch can be unit tested, and there is no model inference cost.
- Use agents when the logic cannot be written down in advance: messy or unstructured input (free text, a photo), unanticipated cases, judgment calls (a customer returns dumbbells for being "too heavy"). Agents generalise from patterns; rules only handle what was anticipated.
- Hybrid (the recommended pattern): rules first because they are cheap and fast; clear-cut cases are approved or declined there. Only undecided cases are escalated to the agent, which may call tools (a vision model, the order system). The agent's recommendation then passes deterministic guardrails, for example anything above a value threshold goes to a human in the loop.

**Common misconceptions.**
- "AI agents have replaced business rules." No; real systems usually combine them.
- "Probabilistic means random." The agent picks from likely answers; the most likely answer usually wins, but consistency is not guaranteed.

**Business or accounting example.** Expense-claim approval: rules auto-approve claims under the policy limit with a valid receipt; an agent reviews the unusual claim with a free-text justification; anything above 5,000 DKK still needs a manager's sign-off. The audit trail for the rule-based approvals is the rule itself.

**Sources.**
- AI Agents vs Business Rules: Which Should Make Decisions?, [00:00] to [02:08] (rules versus agents), [02:08] to [03:11] (deterministic, probabilistic), [04:18] to [05:21] (when to use each, audits, testing, cost), [06:25] to [09:39] (hybrid flow, guardrails, human in the loop)
- Deep Dive into LLMs like ChatGPT (Karpathy), [48:58] (the system is stochastic: same prefix, different outputs)
