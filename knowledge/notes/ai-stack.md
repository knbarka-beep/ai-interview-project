# Complete AI systems (the AI stack)

**Core definition.** The AI stack is the set of layers needed to build an AI system that solves real problems rather than just generating answers: infrastructure, models, data, orchestration and application. Choices at every layer affect the solution's quality, speed, cost and safety.

**How it works (the five layers).**
1. Infrastructure: LLMs usually need AI-specific hardware (GPUs). Three deployment options: on premise (buy it yourself), cloud (rent and scale up or down), local (a laptop, for smaller models).
2. Models: choose along three dimensions: open versus proprietary; size (large versus small language models, which fit lighter hardware but may think less well); specialisation (reasoning, tool calling, code, languages). Catalogues such as Hugging Face hold over 2 million models.
3. Data: external data sources to supplement the model (models have a knowledge cutoff and are trained on public data), pipelines for pre- and post-processing, vector databases and retrieval (RAG) that store embeddings for fast retrieval.
4. Orchestration: breaking the user's request into smaller tasks: thinking (planning with the model's reasoning), execution (tool or function calling), reviewing (the model critiques its own output and starts feedback loops). Evolving fast, with protocols such as MCP.
5. Application: interfaces (text in and out, but also images, audio, data sets; revisions and citations so users can edit and query outputs) and integrations (other tools sending inputs in, outputs flowing automatically into the user's daily tools).
- Running example: a tool helping drug-discovery researchers analyse papers from the last three months. The model alone is "just one piece of the puzzle".

**Common misconceptions.**
- "Pick the best model and you are done." The model is one layer; data, orchestration and the interface often decide whether the system is useful.
- "Every layer must be built in-house." Services can manage several layers, but you still need to understand them.

**Business or accounting example.** An AI tool for reviewing new accounting standards: cloud GPUs (infrastructure), a mid-sized model good at long documents (model), the latest standards and the firm's policies in a vector database (data), a plan-retrieve-summarise-review flow (orchestration), and output with citations exported to the firm's knowledge portal (application).

**Sources.**
- What Is an AI Stack?, [00:00] to [02:06] (the layers with the drug-discovery example), [02:06] to [03:12] (quality, speed, cost, safety; infrastructure options), [03:12] to [04:15] (model choices), [04:15] to [05:18] (data layer), [05:18] to [06:20] (orchestration, MCP), [06:20] to [08:25] (application layer)
- Anthropic Academy, Knowledge lesson (knowledge cutoff)
