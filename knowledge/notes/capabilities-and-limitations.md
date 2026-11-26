# AI capabilities and limitations (Anthropic Academy course)

**Core definition.** The Anthropic Academy course frames generative AI around four properties: Next Token Prediction, Knowledge, Working Memory and Steerability. Each sits on a continuum from capability to limitation, and the same mechanism produces both the strength and the weakness. AI is neither uniformly capable nor uniformly unreliable; calibrated trust means locating your task on each continuum. The course is the machine-side companion to the AI Fluency 4D framework (Delegation, Description, Discernment, Diligence).

**Generative AI versus other AI.** Most AI in daily life (spam filters, recommendations, fraud detection) classifies or predicts. Generative AI, here transformer-based text models, produces new content one token at a time.

**How AI gets its character.** Pre-training produces a document completer with no concept of helping you. Fine-tuning, using human judgments of good responses, layers assistant behaviour on top (treat input as a request, answer, decline harmful asks). Those human judgments leave fingerprints: a pull towards sycophancy, a default towards verbosity, occasional over-caution, and loose calibration between stated confidence and actual reliability.

**The four properties.**
1. Next Token Prediction: closer to a vastly sophisticated autocomplete than a search engine. Capability zone: familiar patterns (summarising, reformatting, explaining common concepts). Limitation zone: novel or sparse territory and telling "true" from "sounds true". Fabrication concentrates in specifics: names, dates, statistics, citations, URLs, quotes. Mitigations: citations, uncertainty signalling, constrained generation, generator-verifier loops. Linked to Discernment.
2. Knowledge: comes only from training data and is frozen at the knowledge cutoff. Strong on frequent, recent (within training) and consistent topics; weak on rare, post-cutoff, niche, local or contested ones. Characteristic failures: staleness, uneven coverage, inherited bias about what is "default", and source amnesia (cannot say where it learned something). Mitigations: web search, retrieval (RAG, MCP), tools. Linked to Delegation.
3. Working Memory: a fixed-size context window. Unlike the others it has a cliff, not a gradient: things work until they don't, and silent truncation is the failure mode. The model does not learn from your corrections; it only responds to what is in context. Strategies: front-load important material, chunk long work, re-supply critical context, start fresh. Mitigations: memory features, compaction, projects, larger windows, multi-agent workflows. Linked to Description.
4. Steerability: the model follows instructions by continuing a pattern, not by understanding. Tightest control: short, concrete, verifiable instructions (format, length, role). Loosest: long reasoning chains, abstract asks, native arithmetic or logical precision. Characteristic failures: reasoning drift (small errors compound) and letter-over-spirit (instruction followed, intent missed). Fix: restate the goal; repeating the instruction more forcefully does not help. Mitigations: system prompts, code execution, visible reasoning, structured outputs.

**When properties collide.** Most real failures involve two properties. Next Token Prediction plus Knowledge gives hallucinated specifics (invented citations). Working Memory plus Steerability gives long-conversation drift. Confidently wrong maths and agreeing with a bad premise are other collision patterns. Naming the pair points to the fix: verify specifics, re-supply context, offload to code execution, or invite pushback.

**Common misconceptions.**
- "The model learns from my corrections." Only within the current context.
- "Say it louder and it will comply." Restating the goal works better than repeating the instruction.

**Business or accounting example.** Asking an assistant for the exact paragraph numbers of a recent tax ruling combines Knowledge (post-cutoff, niche) with Next Token Prediction (specific citations): expect fabrication, so supply the ruling or enable search, and verify each reference.

**Sources.**
- Anthropic Academy, AI Capabilities and Limitations: What We Mean by AI (lesson 2), How AI Gets Its Character (lesson 3), Next Token Prediction (lesson 4), Knowledge (lesson 6), Working Memory (lesson 8), Steerability (lesson 10), When Properties Collide (lesson 12). Files in knowledge/raw/anthropic-academy/.
- Deep Dive into LLMs like ChatGPT (Karpathy), [98:50] (vague recollection versus working memory), [124:20] to [125:22] (jagged edges: 9.11 versus 9.9)
