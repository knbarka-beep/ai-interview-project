# Reasoning models (large reasoning models, LRMs)

**Core definition.** A large reasoning model (LRM) is an LLM trained to "think before it talks": before producing the final answer it generates an internal chain of thought in which it plans, weighs options, tests hypotheses and checks calculations. It still predicts tokens, but it spends extra tokens on reasoning first.

**How it works.**
- Built on an existing pre-trained LLM (broad knowledge and language skills).
- Reasoning-focused fine-tuning: curated datasets of logic puzzles, multi-step maths and coding tasks, each with a full chain-of-thought answer key, so the model learns to plan, execute steps and reach a solution.
- Reinforcement learning: the model solves fresh problems and is rewarded, either by humans (RLHF, thumbs up or down) or by process reward models that judge each reasoning step.
- Distillation: a larger teacher model generates reasoning traces that train a smaller or newer model.
- Karpathy: in RL on problems with verifiable answers the model discovers its own strategies; DeepSeek-R1 showed accuracy rising with training while responses got longer as the model learned to re-check and try other approaches. Thinking models are worth it for hard maths and code; for simple factual questions they are overkill.
- Inference-time (test-time) compute: harder questions get more thinking budget; the model may run several chains and vote, backtrack with tree search, or call a calculator, database or sandbox.
- Why reasoning helps (Karpathy): each token gets a fixed, small amount of computation, so spreading the work over many intermediate tokens makes hard problems solvable.

**Trade-offs.**
- Pros: better at multi-step logic, planning and abstract reasoning; better decisions through internal verification; less prompt engineering ("let's think step by step" is no longer needed). Top benchmark scores today tend to come from reasoning models.
- Cons: higher compute cost (more VRAM, energy, cloud bill) and higher latency. For a fun social media post a regular LLM, or a smaller model, is better value.

**Common misconceptions.**
- "Reasoning models are always the best choice." They cost more and are slower; use them where reflex answers fail.
- "Reasoning models do not predict tokens." They do; they just generate a reasoning trace first.

**Business or accounting example.** Tracing cash flows through four shell companies (the video's own example) or reconciling intercompany balances across subsidiaries justifies a reasoning model; drafting a polite payment reminder does not.

**Sources.**
- What Are Large Reasoning Models?, [00:00] to [01:06] (LLM versus LRM), [01:06] to [02:13] (when it matters, cost), [02:13] to [04:14] (training: tuning, RLHF, process reward models), [04:14] to [05:19] (distillation), [05:19] to [07:27] (test-time compute, pros and cons)
- Deep Dive into LLMs like ChatGPT (Karpathy), [112:07] (spreading computation over tokens), [149:47] to [150:49] (accuracy and longer responses in RL), [159:57] (when to use thinking models)
- Context Engineering vs. Prompt Engineering, [03:04] (chain-of-thought prompting before reasoning models)
