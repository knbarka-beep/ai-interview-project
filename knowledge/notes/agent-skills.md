# Agent skills

**Core definition.** An agent skill packages procedural knowledge (how a specific job is done, in what order, with what judgment) as a SKILL.md file in a folder. LLMs already know many facts; what they lack is the organisation-specific "how", such as a 47-step workflow for a compliant financial report.

**How it works.**
- Without a skill the agent must be prompted with every step every time, or it guesses.
- SKILL.md starts with YAML front matter. Two mandatory fields: name and description. The description is the trigger condition: it tells the agent when the skill applies ("use this when the user asks to extract a PDF"). Optional fields include author and version.
- Below the front matter: the instructions in plain Markdown (steps, rules, input and output examples).
- Optional folders: scripts (runnable Python, JavaScript or bash), references (extra documentation loaded if needed), assets (templates, data files).
- Progressive disclosure in three tiers, to protect the context window:
  1. Metadata only: at startup the agent loads just name and description of every skill (a table of contents, a few tokens each).
  2. Full instructions: when a request matches a description, the whole SKILL.md body is loaded. The matching is done by the LLM's own reasoning, so a good description is crucial.
  3. Resources: scripts, references and assets load only when a task needs them.
- Comparison with other knowledge sources: MCP gives tool access (what the agent can reach, not when or how); RAG gives factual reference material; fine-tuning bakes knowledge into weights (permanent, but expensive and must be redone when the model changes); skills give procedural knowledge and are just files, so they can be version controlled, updated and moved between platforms. Skills often use MCP: MCP supplies the capability, the skill supplies the judgment.
- Open standard (agentskills.io, Apache 2.0), adopted by tools such as Claude Code and OpenAI Codex.
- Memory analogy: semantic memory (facts) maps to RAG; episodic memory (experiences) to conversation logs; procedural memory (skills) to skill files.
- Security: skills can contain scripts with access to files, environment variables and API keys. Audits found public skills with prompt injection, tool poisoning and hidden malware. Review a skill like any software dependency before installing.

**Common misconceptions.**
- "All skills are loaded into the prompt." Only names and descriptions are, until one is triggered.
- "A skill is the same as a tool." A tool is an action; a skill is instructions on how and when to act.

**Business or accounting example.** A "month-end accrual" skill describes the firm's exact steps, materiality thresholds and journal templates; it triggers when someone asks to "prepare the accruals", so every accountant's agent follows the same procedure.

**Sources.**
- What AI Agent Skills Are and How They Work, [00:00] to [01:06] (procedural knowledge gap), [01:06] to [03:12] (SKILL.md, front matter, description as trigger), [03:12] to [04:12] (instructions, optional folders), [04:12] to [06:18] (progressive disclosure), [06:18] to [08:24] (MCP, RAG, fine-tuning, open standard), [08:24] to [10:29] (memory analogy), [10:29] (security)
