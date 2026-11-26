# Question bank

64 questions. Tags: concept (matches a file in `notes/`) and level (1 basic, 2 applied, 3 hard: trade-offs, failure modes, "when would you NOT use X"). Every model answer is grounded in the transcripts; the source line gives video title and timestamp. Interviewers: never show model answers or key points to the candidate during the interview.

---

### Q01 [how-llms-work | L1]
**Question:** In plain terms, what is a large language model and how does it produce text?
**Model answer:** An LLM is a foundation model for text and code: a neural network (for GPT, a transformer) trained on huge amounts of text to predict the next token. It generates an answer one token at a time, each new token conditioned on everything before it.
**Key points:** foundation model for text; trained to predict the next word or token; generates token by token; data plus architecture plus training.
**Source:** How Large Language Models Work [00:00], [02:04] to [03:07]

### Q02 [how-llms-work | L1]
**Question:** What is a parameter, and what does the "large" in large language model refer to?
**Model answer:** A parameter is a value the model adjusts as it learns. "Large" refers to the size of the training data (terabytes or more of text) and the number of parameters; GPT-3 has 175 billion parameters and was trained on about 45 TB of data.
**Key points:** parameter adjusted during learning; more parameters, more complexity; large data and large parameter count.
**Source:** How Large Language Models Work [01:01] to [02:04]

### Q03 [how-llms-work | L2]
**Question:** What is the difference between pre-training and fine-tuning, and why does a company need both to get a useful assistant?
**Model answer:** Pre-training teaches a model general language and knowledge by predicting the next token across vast text; the result is a document completer (Karpathy's "internet document simulator") with no idea of helping you. Fine-tuning on a smaller, specific dataset (for an assistant, example conversations written to labelling instructions) turns it into a specialist or helpful assistant.
**Key points:** pre-training builds broad knowledge; base model only completes documents; fine-tuning on smaller targeted data; assistant behaviour comes from fine-tuning.
**Source:** How Large Language Models Work [03:07] to [04:13]; Deep Dive into LLMs (Karpathy) [60:12] to [63:16], [146:45]; Anthropic Academy, How AI Gets Its Character

### Q04 [how-llms-work | L3]
**Question:** Karpathy describes three training stages using a textbook analogy. What are they, and what does each contribute?
**Model answer:** Pre-training is like reading all the exposition in textbooks: it builds a knowledge base. Supervised fine-tuning is like studying worked solutions from experts: the model learns to imitate expert answers. Reinforcement learning is like doing the practice problems: the model tries, gets feedback on what works and discovers its own ways of solving problems.
**Key points:** exposition, worked solutions, practice problems; knowledge, imitation, trial and error; RL lets the model find its own strategies.
**Source:** Deep Dive into LLMs (Karpathy) [146:45]

### Q05 [ai-ml-genai | L1]
**Question:** How do AI, machine learning, deep learning and generative AI relate to each other?
**Model answer:** They are nested. AI is the broad field of making computers match or exceed human intelligence. Machine learning is a subset where the machine learns patterns from data rather than being programmed. Deep learning is a subset of ML using multi-layer neural networks. Generative AI, built on foundation models, is the most recent layer and produces new content.
**Key points:** nested sets; ML learns from data; deep learning uses layered neural networks; generative AI creates new content.
**Source:** AI, Machine Learning, Deep Learning and Generative AI Explained [01:02] to [06:08]

### Q06 [ai-ml-genai | L2]
**Question:** Give one task where classic machine learning is a better fit than generative AI, and explain why.
**Model answer:** Spotting outliers or making predictions from patterns, for example flagging unusual user behaviour in cyber security or an odd transaction. ML is built to find patterns and anomalies; it does not need to generate content, so it is the natural fit.
**Key points:** prediction and outlier detection; pattern recognition; no content generation needed.
**Source:** AI, Machine Learning, Deep Learning and Generative AI Explained [03:05] to [04:06]

### Q07 [ai-ml-genai | L3]
**Question:** Some say generative AI only regurgitates its training data. How would you respond?
**Model answer:** The video's analogy is music: every note already exists, yet new songs are composed by recombining them. Generative models similarly recombine learned patterns into content that is new. Karpathy adds that a base model can produce text that was not verbatim in any training document. The caveat is that new content is not necessarily true.
**Key points:** recombination can be new; music analogy; output not verbatim from training; new does not mean correct.
**Source:** AI, Machine Learning, Deep Learning and Generative AI Explained [07:08]; Deep Dive into LLMs (Karpathy) [28:35]

### Q08 [transformers | L1]
**Question:** What is a transformer, and what is its key mechanism?
**Model answer:** A transformer is a deep learning architecture that transforms one sequence into another, for example translating a sentence. Its key mechanism is attention, which works out how each token relates to the others in the sequence to give it context.
**Key points:** sequence to sequence; attention mechanism; context for each word; the T in GPT.
**Source:** What are Transformers? [01:03], [04:04]

### Q09 [transformers | L2]
**Question:** Why were transformers a big improvement over recurrent neural networks for training on large datasets?
**Model answer:** RNNs must process input in order, one step at a time. Transformers use attention and do not need to process the sequence in order, so they can process sequences in parallel, which vastly speeds up training.
**Key points:** RNNs sequential; transformers parallel; attention; faster training.
**Source:** What are Transformers? [03:03] to [04:04]

### Q10 [transformers | L3]
**Question:** A colleague says translation is just a lookup from one language to another. Why does that fail, and how does an encoder-decoder transformer handle it?
**Model answer:** Word order and phrasing differ between languages, so word-for-word lookup breaks. In an encoder-decoder transformer the encoder layers build encodings of which parts of the input relate to each other, and the decoder uses that context to generate the output sequence token by token.
**Key points:** word order differs; encoder builds context encodings; decoder generates output; sequence-to-sequence learning.
**Source:** What are Transformers? [02:03] to [03:03]

### Q11 [context-windows | L1]
**Question:** What is a context window, and in what unit is it measured?
**Model answer:** It is the model's working memory: the maximum amount of input it can pay attention to at once, including the conversation so far. It is measured in tokens, which can be characters, parts of words, whole words or short phrases. Roughly 1.5 tokens per English word.
**Key points:** working memory; maximum attended tokens; tokens not words; about 1.5 tokens per word.
**Source:** What is a Context Window? [00:00], [03:12] to [05:23]

### Q12 [context-windows | L2]
**Question:** Besides your own messages, what else takes up space in a context window?
**Model answer:** The model's own responses, the system prompt (often hidden), attached documents or source code, and supplementary information retrieved for RAG. A few long documents can fill a window quickly.
**Key points:** model responses; system prompt; documents and code; RAG content.
**Source:** What is a Context Window? [07:33] to [08:36]

### Q13 [context-windows | L3]
**Question:** If bigger context windows let you include more, why not always use the largest one?
**Model answer:** Three challenges. Compute grows quadratically with sequence length (double the tokens, about four times the processing). Performance can drop: models use information at the start and end best and degrade on content in the middle. Safety: a longer context is a larger attack surface where harmful instructions can be buried.
**Key points:** quadratic compute cost; lost in the middle; larger attack surface for jailbreaks.
**Source:** What is a Context Window? [08:36] to [10:46]

### Q14 [context-windows | L3]
**Question:** Karpathy contrasts knowledge in the parameters with knowledge in the context window. What is the practical lesson for a user?
**Model answer:** Knowledge in the parameters is a vague recollection, like something read months ago; content in the context window is working memory the model can access directly. So if you want an accurate summary or answer about a specific document, paste the document in rather than relying on the model's memory.
**Key points:** parameters are vague recollection; context is working memory; supply the source text for better answers.
**Source:** Deep Dive into LLMs (Karpathy) [98:50] to [100:51]

### Q15 [hallucinations | L1]
**Question:** What is an LLM hallucination? Give an example.
**Model answer:** An output that deviates from facts or contextual logic: plausible-sounding but wrong or invented content. Example: saying the Moon is 54 million km from Earth, which is actually the distance to Mars.
**Key points:** deviates from facts or context; plausible but wrong; concrete example.
**Source:** Why Large Language Models Hallucinate [00:00] to [01:02]

### Q16 [hallucinations | L2]
**Question:** Name three causes of hallucinations.
**Model answer:** Data quality (training data with noise, errors, bias or gaps, and no way to verify); the generation method (decoding such as beam search or sampling trades accuracy against fluency or novelty); and input context (unclear, inconsistent or contradictory prompts).
**Key points:** data quality; generation method; input context.
**Source:** Why Large Language Models Hallucinate [03:11] to [05:18]

### Q17 [hallucinations | L2]
**Question:** As a user, what can you do to reduce hallucinations?
**Model answer:** Give clear, specific prompts with the necessary context; use a lower temperature for more conservative, focused output; use multi-shot prompting with several examples of the desired output; and ground the model in sources, for example with RAG or tools.
**Key points:** specific prompts; lower temperature; multi-shot examples; grounding in sources.
**Source:** Why Large Language Models Hallucinate [06:21] to [08:25]; What is Retrieval-Augmented Generation? [05:10]

### Q18 [hallucinations | L3]
**Question:** Why does a model state a made-up fact confidently instead of saying "I don't know", and how did Meta reduce this for Llama 3?
**Model answer:** In fine-tuning the model imitates training conversations in which the assistant always answers confidently, so it imitates the format of an answer even when it does not know. The network may internally "sense" uncertainty, but that is not wired to saying so. Meta probed which facts the model did not know and added training examples where the correct answer is "I don't know".
**Key points:** imitation of confident answer format; internal uncertainty not surfaced; probe knowledge boundary; train on "I don't know" examples.
**Source:** Deep Dive into LLMs (Karpathy) [84:36] to [87:39]

### Q19 [probabilistic-vs-deterministic | L1]
**Question:** What is the difference between a deterministic and a probabilistic system? Which one is an LLM-based agent?
**Model answer:** A deterministic system always gives the same output for the same input; the output is a fixed function of the input, like a business rules engine. A probabilistic system picks from a probability distribution over possible outputs, so the same request can give different answers. An LLM-based agent is probabilistic.
**Key points:** fixed function of input; distribution over outputs; same input can differ; agents probabilistic, rules deterministic.
**Source:** AI Agents vs Business Rules [02:08] to [03:11]

### Q20 [probabilistic-vs-deterministic | L2]
**Question:** Why might a regulated company prefer a business rules engine for loan eligibility checks?
**Model answer:** The decision is well defined and the inputs are structured. The rule that fired is itself the explanation, which suits audits. Determinism means each branch can be unit tested and behaves the same in production. And there is no model inference cost.
**Key points:** well-defined structured decision; rule is the explanation; testable and consistent; no inference cost.
**Source:** AI Agents vs Business Rules [03:11] to [05:21]

### Q21 [probabilistic-vs-deterministic | L3]
**Question:** Design a refund process that uses both business rules and an AI agent. Where does each go, and why?
**Model answer:** Rules first, because they are cheap and fast: clear-cut cases are approved or declined immediately. Only cases the rules cannot decide (messy or unstructured data such as free text or a photo, unanticipated situations) are escalated to an agent, which can use tools. The agent's recommendation then passes deterministic guardrails, for example anything above a value threshold goes to a human in the loop before the final decision.
**Key points:** rules first for cheap clear cases; escalate ambiguous cases to agent; agent uses tools; deterministic guardrails; human in the loop above threshold.
**Source:** AI Agents vs Business Rules [06:25] to [09:39]

### Q22 [embeddings | L1]
**Question:** What is a word embedding, and why do we need it?
**Model answer:** A representation of a word as a numeric vector that captures meaning, so similar words sit close together in vector space. It is needed because most machine learning algorithms cannot process raw text; they need numbers.
**Key points:** numeric vector; similar meanings close together; ML needs numbers.
**Source:** What are Word Embeddings? [00:00]

### Q23 [embeddings | L2]
**Question:** What is the difference between frequency-based embeddings like TF-IDF and prediction-based embeddings like word2vec?
**Model answer:** TF-IDF scores a word by how frequent it is in one document and how rare across the corpus, so "espresso" scores high in a coffee document and "the" scores low. Prediction-based embeddings learn from context by predicting words: word2vec's CBOW predicts a word from its context and skip-gram predicts the context from a word, capturing semantic relationships such as dog with bark and tail.
**Key points:** TF-IDF frequent in document, rare in corpus; prediction-based learns from context; CBOW and skip-gram; captures semantics.
**Source:** What are Word Embeddings? [04:06] to [06:10]

### Q24 [embeddings | L3]
**Question:** Why are contextual embeddings from transformers better than static word2vec embeddings for a word like "bank"?
**Model answer:** Static embeddings give each word one fixed vector, so "bank" has the same representation for a financial bank and a river bank. Contextual embeddings change the representation depending on the surrounding words, capturing the intended meaning, which improves NLP tasks.
**Key points:** static one vector per word; contextual changes with context; disambiguates meanings.
**Source:** What are Word Embeddings? [07:13]

### Q25 [vector-databases | L1]
**Question:** What is a vector database, and how does it differ from a SQL database?
**Model answer:** A vector database stores data (text, images, audio) as vectors or embeddings and searches by similarity of meaning. A SQL database stores structured data in tables and matches exact values.
**Key points:** stores vectors or embeddings; similarity search; SQL is structured tables.
**Source:** What is a Vector Database? [00:00] to [02:03]

### Q26 [vector-databases | L2]
**Question:** Name three use cases and three benefits of vector databases.
**Model answer:** Use cases: chatbots and natural language processing, image and voice recognition, similarity search and recommendation engines. Benefits: flexibility (ingest any unstructured data), scalability (millions or billions of vectors) and speed (indexed, low-latency queries).
**Key points:** NLP or chatbots; image or voice recognition; similarity search or recommendations; flexibility; scalability; speed.
**Source:** What is a Vector Database? [03:04] to [07:10]

### Q27 [vector-databases | L3]
**Question:** Should a company move its accounting ledger into a vector database? Why or why not?
**Model answer:** No. Vector databases are for similarity search over unstructured content. Structured transactional data belongs in relational databases. The video recommends a polyglot architecture: use the vector database alongside other databases, for example for policies and documents an assistant retrieves, not as a replacement.
**Key points:** vector DB for similarity over unstructured data; ledger is structured; polyglot architecture; complement not replace.
**Source:** What is a Vector Database? [07:10]

### Q28 [rag | L1]
**Question:** What does retrieval-augmented generation mean?
**Model answer:** Before generating, the system retrieves relevant content from a content store (the internet or a closed set of documents) and gives it to the LLM together with the user's question, so the answer is grounded in that content.
**Key points:** retrieve first; content store open or closed; combine with question; then generate.
**Source:** What is Retrieval-Augmented Generation? [02:03] to [04:08]

### Q29 [rag | L2]
**Question:** Which two LLM problems does RAG address, and how?
**Model answer:** Being out of date: new information is added by updating the data store, without retraining the model. Having no source: the model is instructed to use primary source data and can give evidence for its answer, which makes hallucination and data leakage less likely.
**Key points:** out of date fixed by updating store; no retraining; sources and evidence; fewer hallucinations.
**Source:** What is Retrieval-Augmented Generation? [01:00], [04:08] to [05:10]

### Q30 [rag | L3]
**Question:** What can go wrong with RAG even when the model itself is good?
**Model answer:** If the retriever is not good enough, the model gets poor grounding and gives poor answers, or it says "I don't know" to a question that could have been answered. That is why both the retriever and the generator need improving. Retrieved content can also carry indirect prompt injections.
**Key points:** retriever quality limits answers; answerable questions refused; work on both sides; poisoned retrieved content.
**Source:** What is Retrieval-Augmented Generation? [05:10] to [06:12]; What Is a Prompt Injection Attack? [05:08]

### Q31 [prompt-vs-context-engineering | L1]
**Question:** What is the difference between prompt engineering and context engineering?
**Model answer:** Prompt engineering is crafting the input text: instructions, examples, formatting cues. Context engineering is the system-level discipline of programmatically assembling everything the model sees at inference: prompts plus retrieved documents, memory, state and tools.
**Key points:** prompt is the wording; context is everything assembled; system level; includes RAG, memory, tools.
**Source:** Context Engineering vs. Prompt Engineering [00:00], [02:00]

### Q32 [prompt-vs-context-engineering | L2]
**Question:** Name and briefly explain three prompt engineering techniques.
**Model answer:** Role assignment (tell the model who it is, for example a senior security reviewer); few-shot examples (2 or 3 input and output pairs that show the format); chain of thought ("think step by step" to avoid jumping to conclusions); constraint setting ("max 100 words", "only use the provided context"). Any three.
**Key points:** role; few-shot; chain of thought; constraints.
**Source:** Context Engineering vs. Prompt Engineering [02:00] to [04:06]

### Q33 [prompt-vs-context-engineering | L3]
**Question:** The travel agent booked a 900 euro hotel that breaks company policy. Was that a prompt engineering or a context engineering failure, and how would you fix it?
**Model answer:** Context engineering: the agent never had the travel policy. The fix is to make the policy available, for example a JSON file with maximum hotel rates retrieved via RAG, and to give the agent tools such as a calendar or conference lookup. No wording of the prompt can supply facts the model does not have.
**Key points:** missing policy is a context failure; provide policy via retrieval; tools for verification; prompts cannot supply missing facts.
**Source:** Context Engineering vs. Prompt Engineering [01:00] to [02:00]

### Q34 [tool-calling | L1]
**Question:** What is tool calling?
**Model answer:** A technique that connects an LLM to real-time data and actions (APIs, databases, code). The app sends the messages with a list of tool definitions; the model recommends a tool call; the app executes it and sends the result back; the model then gives a final answer or asks for another tool.
**Key points:** connects to external data; tool definitions; model recommends, app executes; result returned to model.
**Source:** What is Tool Calling? [00:00] to [01:03]

### Q35 [tool-calling | L2]
**Question:** What goes into a tool definition, and why is the description important?
**Model answer:** The tool's name, a description of what it does and when to use it, and its input parameters. The description is how the model decides whether and how to use the tool.
**Key points:** name; description of what and when; input parameters; guides model choice.
**Source:** What is Tool Calling? [01:03]; Context Engineering vs. Prompt Engineering [06:06]

### Q36 [tool-calling | L3]
**Question:** What are the risks of traditional tool calling, and how does embedded tool calling reduce them?
**Model answer:** The model can hallucinate or make incorrect tool calls. In embedded tool calling a library or framework sits between the application and the LLM, holds the tool definitions, executes the calls itself and retries when needed, which reduces wrong calls.
**Key points:** hallucinated or incorrect calls; library between app and model; library executes and retries.
**Source:** What is Tool Calling? [02:08] to [04:18]

### Q37 [tool-calling | L3]
**Question:** Why does Karpathy prefer that a model uses a code tool instead of doing arithmetic or counting in its head?
**Model answer:** Each token gets only a small, fixed amount of computation in one forward pass, so asking the model to count or calculate in a single token asks too much. A Python interpreter computes exactly; the model only has to write the code.
**Key points:** fixed computation per token; mental arithmetic unreliable; tool gives exact answer.
**Source:** Deep Dive into LLMs (Karpathy) [112:07], [118:13]

### Q38 [mcp-and-apis | L1]
**Question:** What is MCP, and what metaphor is often used for it?
**Model answer:** Model Context Protocol, an open standard introduced by Anthropic in late 2024 that standardises how AI applications connect LLMs to external data and tools. It is compared to a USB-C port: one standard connection for many different peripherals.
**Key points:** open standard; Anthropic 2024; connects LLMs to data and tools; USB-C metaphor.
**Source:** MCP vs API [00:00] to [01:03]

### Q39 [mcp-and-apis | L2]
**Question:** What are the three primitives an MCP server can expose?
**Model answer:** Tools (functions the AI can call, such as get_weather), resources (read-only data such as files or database schemas) and prompt templates (predefined suggested prompts). Many servers only expose tools.
**Key points:** tools; resources; prompt templates.
**Source:** MCP vs API [03:15] to [05:21]

### Q40 [mcp-and-apis | L3]
**Question:** Is MCP a replacement for APIs? Explain the relationship and the main differences.
**Model answer:** No, they are layers. Many MCP servers are wrappers around existing APIs (the GitHub MCP server translates tool calls into GitHub REST requests). Both are client-server abstractions. Differences: MCP is purpose-built for LLM apps, supports dynamic discovery at runtime (tools/list) and is standardised across servers, whereas each API is unique and usually has no runtime discovery, so clients must be updated by developers.
**Key points:** layers not rivals; MCP wraps APIs; dynamic discovery; standardised interface; APIs unique per service.
**Source:** MCP vs API [09:35] to [11:40]

### Q41 [ai-agents | L1]
**Question:** What is an AI agent, and what three capabilities does it have?
**Model answer:** A system where an LLM is in charge of the control logic: it plans and decides the steps itself. Its capabilities are to reason (plan and think through steps), to act (call tools) and to access memory (reasoning logs and conversation history).
**Key points:** LLM controls the logic; reason; act through tools; memory.
**Source:** What are AI Agents? [04:11] to [07:18]

### Q42 [ai-agents | L2]
**Question:** What is a compound AI system, and how does an agent differ from a fixed RAG pipeline?
**Model answer:** A compound AI system combines a model with other components such as databases, tools and verifiers instead of relying on the model alone. A typical RAG pipeline has programmatic control logic defined by a human (always search the vacation database), so it fails on unexpected queries. An agent lets the LLM decide the path.
**Key points:** model plus components; programmatic control logic; human-defined path fails on off-topic queries; agent decides path.
**Source:** What are AI Agents? [02:07] to [05:11]

### Q43 [ai-agents | L3]
**Question:** When would you NOT use an agentic approach?
**Model answer:** For narrow, well-defined problems where every query should be handled the same way. A programmatic path is more efficient and predictable there, while an agent may loop and iterate unnecessarily. Agents pay off for complex tasks with many possible paths, such as solving GitHub issues.
**Key points:** narrow, well-defined problem; programmatic route more efficient; agents may loop unnecessarily; agents for complex varied tasks.
**Source:** What are AI Agents? [10:22] to [11:24]

### Q44 [ai-agents | L2]
**Question:** Describe how a ReAct agent works.
**Model answer:** ReAct combines reasoning and acting. The model is prompted to think slowly and plan, then act, possibly calling a tool, then observe the result (which may be wrong or an error), and decide whether it answers the question or whether to adjust the plan, looping until a final answer.
**Key points:** reason then act; tool call; observe result; iterate until final answer.
**Source:** What are AI Agents? [07:18] to [09:20]

### Q45 [business-workflows | L1]
**Question:** Why do many AI agents that work in demos fall short in production?
**Model answer:** Not because the technology is incapable, but because real problems span multiple systems, involve policies, approvals and rules, have to fit existing workflows, and need a human in the loop.
**Key points:** multiple systems; policies and approvals; existing workflows; human in the loop.
**Source:** Building AI Agents for Real-World Problems & Workflows [00:00] to [01:06]

### Q46 [business-workflows | L2]
**Question:** In invoice processing, where does an AI agent add the most value, and where is the real difficulty?
**Model answer:** The happy path (extract data, match against records, validate against rules, route approval, update downstream systems) is straightforward. The real difficulty is exceptions: missing, mismatched or non-standard data. The agent adds value by handling predictable flows consistently and surfacing only the exceptions for human review.
**Key points:** happy path easy; exceptions are the hard part; consistent handling; exceptions to humans.
**Source:** Building AI Agents for Real-World Problems & Workflows [04:14] to [05:24]

### Q47 [business-workflows | L3]
**Question:** The video says "the hard part isn't reasoning". What is the hard part, and what characteristics do successful production agents share?
**Model answer:** The hard part is reliably orchestrating multiple systems while respecting policy and timing constraints. Successful agents are narrowly scoped, orchestrate across systems, apply rules, keep a human in the loop and are designed for integration rather than isolation; they act as coordination layers rather than standalone decision makers.
**Key points:** orchestration under policy and timing constraints; narrow scope; rules; human in the loop; integration; coordination layer.
**Source:** Building AI Agents for Real-World Problems & Workflows [02:11], [06:26]

### Q48 [agent-skills | L1]
**Question:** What is an agent skill, and what are the two mandatory fields in a SKILL.md file?
**Model answer:** A skill packages procedural knowledge, how to do a specific task, as a SKILL.md Markdown file in a folder. The YAML front matter must contain a name and a description; the description is the trigger telling the agent when to use it.
**Key points:** procedural knowledge; SKILL.md in a folder; name and description; description is trigger.
**Source:** What AI Agent Skills Are and How They Work [01:06] to [03:12]

### Q49 [agent-skills | L2]
**Question:** Explain progressive disclosure. Why is it needed?
**Model answer:** Loading hundreds of full skills would blow the context window's token budget. So tier one loads only each skill's name and description at startup; tier two loads the full instructions when a request matches a description; tier three loads scripts, references and assets only when the task needs them.
**Key points:** protects context window; metadata first; full body on match; resources on demand.
**Source:** What AI Agent Skills Are and How They Work [04:12] to [06:18]

### Q50 [agent-skills | L3]
**Question:** Compare skills with MCP, RAG and fine-tuning as ways to give an agent knowledge. What are the security risks of skills?
**Model answer:** MCP gives tool access, what the agent can reach, but not when or how to use it. RAG gives factual reference material but does not teach how to do something. Fine-tuning bakes knowledge into weights: permanent but expensive, and must be redone when the model changes. Skills give procedural knowledge and are just files: version-controlled, easy to update and portable. Risk: skills can run scripts with access to files, environment variables and API keys, and public skills have been found with prompt injection, tool poisoning and malware, so review them like software dependencies.
**Key points:** MCP access; RAG facts; fine-tuning weights and cost; skills procedures as files; scripts with access; review before installing.
**Source:** What AI Agent Skills Are and How They Work [06:18] to [08:24], [10:29]

### Q51 [memory | L1]
**Question:** What are the four types of agent memory in the CoALA framework?
**Model answer:** Working memory (the context window), semantic memory (facts and knowledge, often Markdown files such as CLAUDE.md), procedural memory (how to do things, implemented as skills) and episodic memory (distilled records of past interactions).
**Key points:** working; semantic; procedural; episodic.
**Source:** The Four Types of Memory Every AI Agent Needs [01:03] to [08:32]

### Q52 [memory | L3]
**Question:** Why is episodic memory the hardest type to get right, and does every agent need all four types?
**Model answer:** Saving every transcript is not useful, so systems must distil what is worth remembering, and decide what to delete and when information becomes obsolete (forgetting is an engineering problem). Not every agent needs all four: a reflex agent like a thermostat needs only working memory, a password-reset bot needs working and procedural, a coding agent needs all four.
**Key points:** distillation; deletion and obsolescence; forgetting is engineering; reflex, password reset and coding examples.
**Source:** The Four Types of Memory Every AI Agent Needs [06:20] to [09:35]

### Q53 [reasoning-models | L1]
**Question:** How does a large reasoning model differ from a standard LLM?
**Model answer:** It still predicts tokens, but first it "thinks": it generates an internal chain of thought to plan, weigh options and check calculations before giving its answer, instead of answering straight away with the statistically likely continuation.
**Key points:** thinks before answering; chain of thought; plans and checks; still predicts tokens.
**Source:** What Are Large Reasoning Models? [00:00] to [01:06]

### Q54 [reasoning-models | L3]
**Question:** When would you NOT use a reasoning model?
**Model answer:** When the task is simple, for example a social media post or a factual question, because reasoning costs more compute (more VRAM, energy, a bigger cloud bill) and adds latency. A regular or smaller model is better value there. Use reasoning models for multi-step logic, planning, debugging or complex maths.
**Key points:** simple tasks; higher cost; higher latency; use for multi-step problems.
**Source:** What Are Large Reasoning Models? [01:06], [06:20] to [07:27]; Deep Dive into LLMs (Karpathy) [159:57]

### Q55 [ai-stack | L2]
**Question:** Name the five layers of the AI stack and one choice you make at each.
**Model answer:** Infrastructure (on premise, cloud or local GPUs); models (open or proprietary, size, specialisation); data (sources, pipelines, vector databases and RAG); orchestration (planning, tool calling, reviewing); application (interface such as text or images with citations, and integrations with other tools).
**Key points:** infrastructure; models; data; orchestration; application; one choice each.
**Source:** What Is an AI Stack? [00:00] to [08:25]

### Q56 [prompt-injection | L2]
**Question:** What is the difference between direct and indirect prompt injection?
**Model answer:** In direct injection the attacker types the malicious instructions into the system. In indirect injection the instructions are hidden in data the system consumes, such as training data or documents and web pages pulled in by RAG, so an innocent user's request triggers them.
**Key points:** direct by attacker; indirect via poisoned data; RAG documents; innocent user triggers.
**Source:** What Is a Prompt Injection Attack? [04:05] to [05:08]

### Q57 [prompt-injection | L3]
**Question:** Why are LLMs fundamentally vulnerable to prompt injection, and what defences would you put in place for an agent that can make payments?
**Model answer:** In traditional software, code and user input are separate; in an LLM, instructions and input are both text and the boundary is murky. Defences: least privilege (only the capabilities needed), human in the loop for important actions such as payments, input filtering, curated data, RLHF and tools that scan models and vet API calls. There is no single fix.
**Key points:** instructions and data mixed; least privilege; human approval of payments; filters; no single solution.
**Source:** What Is a Prompt Injection Attack? [03:04] to [04:05], [07:09] to [10:14]

### Q58 [benchmarks | L2]
**Question:** What are the three steps of running an LLM benchmark, and name two limitations of benchmarks.
**Model answer:** Prepare sample data, test the model (zero-shot, few-shot or fine-tuned), and score with metrics such as accuracy, recall or perplexity. Limitations: they may miss edge cases specific to your problem; they can cause overfitting so scores do not reflect unseen data; and they have a finite lifespan once models max them out.
**Key points:** data, test, score; metrics; edge cases; overfitting; finite lifespan.
**Source:** What are Large Language Model Benchmarks? [00:00] to [02:06], [05:09]

### Q59 [evaluating-ai-outputs | L3]
**Question:** What is LLM as a judge, and which biases do you need to guard against?
**Model answer:** Using an LLM to evaluate outputs, either by direct assessment against a rubric or by pairwise comparison (A or B). It scales, is flexible and handles subjective qualities without a reference. Biases: positional bias (favours a position), verbosity bias (favours longer answers) and self-enhancement bias (favours its own outputs). Mitigate with checks such as positional swaps.
**Key points:** direct assessment and pairwise; scale and nuance; positional, verbosity and self-enhancement bias; positional swaps.
**Source:** LLM as a Judge [00:00] to [05:06]

### Q60 [explainability | L2]
**Question:** What is explainable AI, and how could it help a bank whose fraud model flags a customer's transaction?
**Model answer:** XAI lets humans understand how a model reaches its results, so they can trust or challenge them. A dashboard could show the main factors (amount, location) and how much each mattered, plus the minimum change that would flip the decision. It also helps detect drift, meet regulatory standards and lets the customer challenge the outcome. Techniques include LIME and DeepLIFT.
**Key points:** understand model decisions; factors and weights; counterfactual; drift; regulation and right to challenge.
**Source:** What is Explainable AI? [02:05] to [06:17]

### Q61 [synthetic-data | L2]
**Question:** What is synthetic data, and what is its main weakness?
**Model answer:** Artificially generated data that replicates the properties of real data, used when real data is scarce or confidential (financial records, medical histories); it is cheap and perfectly labelled. Its main weakness is that it cannot capture the full variety of real-world factors or unanticipated events, like Leicester City winning the league at 5,000 to 1.
**Key points:** artificially generated; replicates real properties; privacy and cost; misses unexpected real events.
**Source:** What is Synthetic Data? [01:06] to [04:10]

### Q62 [selecting-business-applications | L3]
**Question:** A CFO wants to use generative AI for financial forecasting. What would you advise, using the four considerations from the course?
**Model answer:** Forecasting usually does not need GenAI; existing forecasting models do it at a fraction of the cost. Check needs (is GenAI really needed or does existing ML do it at lower TCO), capabilities, integration with the current IT stack, and skills. Match the problem to the technology, and use existing investments where they fit.
**Key points:** forecasting rarely needs GenAI; lower cost alternatives; needs, capabilities, integration, skills; TCO and ROI.
**Source:** Select the right AI use case for your business [01:05] to [02:08]

### Q63 [capabilities-and-limitations | L2]
**Question:** What are the four properties of generative AI in the Anthropic Academy course, and what is meant by "calibrated trust"?
**Model answer:** Next Token Prediction, Knowledge, Working Memory and Steerability. Each sits on a continuum from capability to limitation, and the same mechanism produces both. Calibrated trust means locating your task on each continuum rather than trusting or distrusting the AI wholesale.
**Key points:** four properties named; continuum; same mechanism gives strength and weakness; locate the task.
**Source:** Anthropic Academy, What We Mean by AI (lesson 2)

### Q64 [capabilities-and-limitations | L3]
**Question:** An assistant gives you a summary with a fabricated citation. Using the "when properties collide" idea, which properties are involved and what is the fix?
**Model answer:** Next Token Prediction meets Knowledge: the model generates plausible specifics (fabrication concentrates in names, dates, citations) about something poorly represented in its training data. The fix is to verify specifics and supply the source or use retrieval or search.
**Key points:** two properties interacting; next token prediction plus knowledge; specifics are where fabrication concentrates; verify and supply sources.
**Source:** Anthropic Academy, When Properties Collide (lesson 12) and Next Token Prediction (lesson 4)
