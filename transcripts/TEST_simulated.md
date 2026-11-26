# TEST ONLY: simulated interview (not a deliverable)

This is a test of `.claude/skills/interview/SKILL.md`, run by the agent that built the project, against a **scripted candidate** whose answers were written in advance. Answer 2 is deliberately wrong to check that the feedback catches it. The `date` readings are real but only seconds apart, because the answers were scripted rather than typed. This file is not one of the real interview transcripts required by the assignment.

- Date: 2026-11-26
- Start: 23:16:28 (from `date`)
- End: 23:16:39 (from `date`)
- Questions: 7 main questions plus 1 follow-up; levels 1, 1, 2, 2, 3, 3, 3
- Concepts: context windows, RAG, probabilistic versus deterministic, agent skills, AI agents, evaluating AI outputs, prompt injection

---

**Interviewer:** Welcome. This interview takes about five minutes and has 6 to 8 questions that get gradually harder. I will give you feedback at the end. First question: what is a context window, and in what unit is it measured?

**Candidate:** It's basically the model's working memory, how much text it can look at in one go, including the conversation so far. It's measured in tokens, not words; a token can be a word or part of a word, roughly one and a half tokens per word.

`date`: 23:16:29

**Interviewer:** Thank you. Question 2: what does retrieval-augmented generation mean?

**Candidate:** RAG is when you retrain or fine-tune the model on your company's documents so that it learns them and can answer questions about them.

`date`: 23:16:30

**Interviewer:** Thank you. A follow-up on the same topic: if a company policy changes, what would you need to do to keep a RAG system's answers up to date?

**Candidate:** I suppose you'd have to retrain it again on the new version of the policy.

`date`: 23:16:32

**Interviewer:** Thank you. Question 3: why might a regulated company prefer a business rules engine for loan eligibility checks rather than an AI agent?

**Candidate:** Because the decision is well defined and the data is structured, so you can write the rules in advance. Rules are deterministic, so the same input always gives the same result, and the rule that fired is the explanation, which is good for auditors. You can unit test each branch, and there's no model inference cost.

`date`: 23:16:33

**Interviewer:** Thank you. Question 4: AI agents can have hundreds of skills installed. Explain how they avoid filling the context window with them.

**Candidate:** They only load the name and description of each skill at the start, and then load the full skill file when it's needed.

`date`: 23:16:34

**Interviewer:** Thank you. Question 5: when would you NOT use an agentic approach?

**Candidate:** When the problem is narrow and well defined, like only ever answering questions about vacation days. Then a fixed programmatic path is cheaper and more predictable, and an agent might just loop around unnecessarily. Agents are worth it when there are lots of possible paths, like fixing GitHub issues.

`date`: 23:16:35

**Interviewer:** Thank you. Question 6: if you use an LLM to judge the quality of other LLM outputs, which biases do you need to guard against?

**Candidate:** Positional bias, where it keeps picking the first option. You can check that by swapping the order.

`date`: 23:16:36

**Interviewer:** Thank you. Last question: why are LLMs fundamentally vulnerable to prompt injection, and what defences would you put in place for an agent that can make payments?

**Candidate:** In normal software the code and the user input are separate, but in an LLM the instructions and the data are all just text, so the line is blurry. For payments I'd use least privilege so it can only do what it needs, a human approving payments before they go out, and filters on the inputs. And there's no single fix, it's an arms race.

`date`: 23:16:37

---

## Feedback

`date`: 23:16:39

**Overall:** A solid interview with clear, well-structured answers on agents, business rules and security, but one important misconception about RAG. Duration 23:16:28 to 23:16:39 (scripted test, so far shorter than a real five-minute interview).

**Strengths:**
- Context windows: correct definition as working memory, measured in tokens, with the 1.5 tokens per word rule of thumb.
- Probabilistic versus deterministic: covered all four reasons (well-defined structured decision, determinism, rule as explanation, testing and no inference cost).
- AI agents: correctly identified narrow, well-defined problems as the case for programmatic control.
- Prompt injection: explained the mixing of instructions and data and gave layered defences.

**Knowledge gaps:**
- Agent skills: you described tiers one and two of progressive disclosure but missed tier three (scripts, references and assets load only when a task needs them) and why it is needed (to protect the token budget).
- LLM as a judge: you named positional bias but missed verbosity bias (favouring longer outputs) and self-enhancement bias (favouring its own outputs).

**Incorrect answers:**

> You said: "RAG is when you retrain or fine-tune the model on your company's documents so that it learns them and can answer questions about them."

Correct: RAG does not change the model. At question time the system retrieves relevant content from a content store and adds it to the prompt together with the question, and the model generates its answer from that content. Source: `knowledge/notes/rag.md`; What is Retrieval-Augmented Generation? [02:03] to [04:08].

> You said: "I suppose you'd have to retrain it again on the new version of the policy."

Correct: one of RAG's main advantages is that you only update the data store; no retraining is needed, and the next question retrieves the new policy. Source: `knowledge/notes/rag.md`; What is Retrieval-Augmented Generation? [04:08] to [05:10].

**What to review:**
- `knowledge/notes/rag.md`; What is Retrieval-Augmented Generation? [02:03] to [05:10]
- `knowledge/notes/agent-skills.md`; What AI Agent Skills Are and How They Work [04:12] to [06:18]
- `knowledge/notes/evaluating-ai-outputs.md`; LLM as a Judge [03:04] to [05:06]
- Contrast with fine-tuning: `knowledge/notes/agent-skills.md` (fine-tuning bakes knowledge into weights); What AI Agent Skills Are and How They Work [07:22]

---

## Test result

- One question at a time, waited for each answer: yes.
- Started at level 1 and moved upwards: yes (1, 1, 2, 2, 3, 3, 3).
- Weak answer got exactly one follow-up at the same level: yes (question 2).
- Different concepts covered: 7 concepts.
- `date` run at the start and after each answer: yes.
- Deliberately wrong answer caught in "Incorrect answers", quoted, corrected, with source: yes.
- Model answers not revealed during the interview: yes.
