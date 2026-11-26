# Evaluating AI outputs (LLM as a judge)

**Core definition.** LLM as a judge means using an LLM to evaluate the outputs of (other) LLMs, such as chatbot replies or summaries. It addresses two problems: traditional metrics may not fit the task, and manual labelling of hundreds of outputs is slow.

**How it works.**
- Reference-free evaluation, two strategies:
  - Direct assessment: you design a rubric (for example "is this summary clear and coherent? yes or no") and each output is labelled against it.
  - Pairwise comparison: the judge is asked which of two outputs is better (A or B); with many outputs, a ranking algorithm turns the comparisons into an overall ranking.
- User research on IBM's open-source EvalAssist: about half preferred direct assessment (clarity and control over the rubric), about a quarter preferred pairwise (especially for subjective tasks), the rest combined them (direct assessment for compliance, then pairwise ranking to pick the best). The choice is task- and user-dependent.
- Benefits: scale (thousands of outputs, quick and structured feedback); flexibility (criteria naturally shift as you see more data, and you can refine the judge prompt); nuance (judges subjective qualities such as "does it sound human?" without a reference, unlike word-overlap metrics such as BLEU and ROUGE).
- Drawbacks (biases):
  - Positional bias: favours an option because of its position (always A).
  - Verbosity bias: favours longer outputs even if repetitive or off track.
  - Self-enhancement bias: favours outputs it generated itself.
- Mitigation: frameworks that catch these, for example positional swaps (swap A and B and check whether the verdict changes). Bias does not mean the system is broken, only that you must stay vigilant.
- Link to training: RLHF uses a reward model, itself a neural network simulating human preferences; Karpathy warns it is a lossy simulation that RL can game.

**Common misconceptions.**
- "An LLM judge is objective." It has systematic biases.
- "LLM judges replace humans entirely." Humans still design rubrics and spot-check, especially for high-stakes judgments.

**Business or accounting example.** A firm testing an AI that drafts management-letter points uses an LLM judge with a rubric (accurate, specific, actionable) to score 500 drafts overnight, swaps positions in pairwise tests, and has a senior auditor review a sample to check the judge.

**Sources.**
- LLM as a Judge: Scaling AI Evaluation Strategies, [00:00] to [01:01] (why, two strategies), [01:01] to [02:02] (direct assessment, pairwise, EvalAssist research), [02:02] to [03:04] (scale, flexibility), [03:04] to [05:06] (nuance, BLEU and ROUGE, biases), [05:06] (positional swaps, vigilance)
- Deep Dive into LLMs like ChatGPT (Karpathy), [177:17] to [180:20] (reward model as simulator of human preferences, lossy simulation)
- What are Large Language Model Benchmarks?, [05:09] (limits of fixed benchmarks)
