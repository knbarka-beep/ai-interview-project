# Benchmarks

**Core definition.** LLM benchmarks are standardised frameworks for assessing LLM performance: they supply a task, evaluate the model's output with a specific metric and produce a score (often 0 to 100). They let you compare models for a task and guide fine-tuning.

**How it works (three steps).**
1. Prepare sample data: text documents, coding problems or maths problems, depending on the use case.
2. Test the model: zero-shot (no examples), few-shot (some labelled examples) or fine-tuned, which refers to how much labelled data the model gets before testing.
3. Score (arguably the most important step): compare the output with the expected solution using metrics such as accuracy (share of correct predictions), recall (true positives found) and perplexity (how well the model predicts). Several metrics are often combined into one score.
- Track-team analogy: three races, score is the share passed (100, 66, 33). LLM example: three models on a science test with accuracy 90%, 70% and 30%; LLM 1 is theoretically best for that test.

**Limitations.**
- May miss edge cases or very specific, unusual scenarios; the benchmark may not match your actual problem.
- Can be too specific and cause overfitting, so the score does not reflect performance on new, unseen data.
- Finite lifespan: once models hit the top score, the benchmark must be replaced with a harder one.
- Related: open-ended outputs (summaries, explanations) are hard to score with fixed metrics, which is where LLM-as-a-judge comes in.

**Common misconceptions.**
- "The highest benchmark score means the best model for me." Only for tasks like the benchmark's; test on your own use case.
- "A benchmark score is permanent truth." Benchmarks saturate and can be overfitted.

**Business or accounting example.** Before choosing a model to extract fields from invoices, a firm builds its own small benchmark of 200 labelled invoices and measures accuracy per field, because public benchmarks do not test Danish invoices.

**Sources.**
- What are Large Language Model Benchmarks?, [00:00] (definition, purpose), [00:00] to [02:06] (three steps, zero-shot, few-shot, metrics), [02:06] to [05:09] (track team and science test examples), [05:09] (limitations)
- What Are Large Reasoning Models?, [07:27] (reasoning models top benchmarks)
- LLM as a Judge: Scaling AI Evaluation Strategies (see evaluating-ai-outputs.md)
