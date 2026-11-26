# Business workflows (AI agents for real-world problems)

**Core definition.** In production, successful AI agents are not standalone decision makers but coordination layers: they maintain context, orchestrate actions across systems, enforce rules and decide when control passes to a human.

**Why real-world agents are hard.** Many agents fail when moving from demo to production, not because the technology is incapable, but because real problems span multiple systems, involve many policies, approvals and rules, must fit existing workflows, and need a human in the loop.

**Four recurring patterns.**
1. Multi-step orchestration across systems, managing state, timing, rules and exceptions. Example: employee onboarding (provision access, order equipment, schedule activities, assign and track training). The agent uses signals such as role, location and start date. "The hard part isn't reasoning", it is reliable orchestration within policy and timing constraints.
2. Policy-governed action execution, where risk, rules and access control decide what the agent may do. Example: IT support. Low-risk requests (password reset) are executed automatically; ambiguous or high-risk ones are escalated. Explicit control boundaries make behaviour predictable.
3. Well-defined processes where exceptions are the real challenge. Example: invoice processing or order management: extract data, match against records, validate against rules, route approvals, update downstream systems. The happy path is easy; missing, mismatched or non-standard data is the hard part. Agents handle the predictable flow and surface exceptions for human review.
4. Triage and routing of high volumes. Example: customer service: categorise requests, route to teams, suggest responses from history. Humans still resolve the issues; agents make priority and routing consistent at scale.

**Common characteristics of successful agents.** Narrowly scoped; orchestrate across systems; apply rules; keep a human in the loop; designed for integration, not isolation. They feel like well-designed components of a larger architecture, not flashy features. Their value comes from alignment with real workflows, limits and control structures.

**Common misconceptions.**
- "The value of agents is full autonomy." The video argues the opposite: the value is in fitting rules and accountability.
- "Reasoning is the bottleneck." In practice, integration and exception handling are.

**Business or accounting example.** Three-way match in accounts payable (purchase order, goods receipt, invoice): the agent auto-posts matched invoices and routes mismatches above a tolerance to a clerk with a short explanation.

**Sources.**
- Building AI Agents for Real-World Problems & Workflows, [00:00] to [01:06] (demo versus production, core challenges), [01:06] to [02:11] (coordination layer, onboarding), [02:11] to [04:14] (policy-governed execution, IT support), [04:14] to [06:26] (invoice processing, triage), [06:26] to [07:29] (characteristics)
- AI Agents vs Business Rules, [06:25] to [09:39] (hybrid flow with guardrails and human in the loop)
