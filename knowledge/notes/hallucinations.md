# Hallucinations

**Core definition.** A hallucination is an LLM output that deviates from facts or contextual logic: plausible-sounding but wrong or invented content, from minor inconsistencies to completely fabricated statements.

**Types (by granularity).**
- Sentence contradiction: a sentence contradicts an earlier one ("the sky is blue today", then "the sky is green today").
- Prompt contradiction: the output contradicts the prompt (asked for a positive review, it writes a negative one).
- Factual contradiction: a plain factual error (the Moon is 54 million km away; that is the distance to Mars).
- Nonsensical or irrelevant information that has no place in the answer.

**Why they happen.**
- Data quality: training data contains noise, errors, bias and gaps; the model generalises without being able to verify.
- Generation method: decoding methods such as beam search, sampling or maximum likelihood trade fluency against diversity and accuracy against novelty; beam search can favour generic high-probability words.
- Input context: unclear, inconsistent or contradictory prompts mislead the model (the Garfield example).
- Underneath, the model imitates the format of a confident answer. Karpathy: the training data shows assistants answering confidently, so the model takes its best guess even when an internal signal of uncertainty exists.

**How to reduce them.**
- Clear, specific prompts with the needed context.
- Active mitigation: a lower temperature gives more conservative, focused output; a higher temperature gives more creative output and more room for hallucination.
- Multi-shot prompting: give several examples of the desired output.
- Training fix (Meta, Llama 3): probe what the model does not know and add training examples where the right answer is "I don't know".
- Tools: let the model search the web or retrieve documents so the facts sit in the context window (see RAG, tool calling).

**Common misconceptions.**
- "The model is lying." It has no intent; it produces likely text.
- "A confident tone means it is right." Fluency and accuracy are separate properties.
- "Hallucinations will disappear completely." They decline as reasoning improves, but they come from how the model generates text, so verification stays necessary.

**Business or accounting example.** Asked for the paragraph in a standard that covers a niche topic, an LLM may invent a plausible paragraph number. An accountant must verify every citation against the standard itself.

**Sources.**
- Why Large Language Models Hallucinate, [01:02] to [03:11] (definition, types), [03:11] to [05:18] (causes), [06:21] to [08:25] (prompts, temperature, multi-shot)
- Deep Dive into LLMs like ChatGPT (Karpathy), [84:36] to [87:39] (imitating the answer format, Meta's "I don't know" fix), [93:44] (tool use as mitigation)
- Anthropic Academy, Next Token Prediction and Knowledge lessons
