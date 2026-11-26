# Transformers

**Core definition.** A transformer is a deep learning architecture that transforms one sequence into another (for example an English sentence into French). It is the "T" in GPT (generative pre-trained transformer). Its defining feature is the attention mechanism.

**How it works.**
- Original design: an encoder works on the input sequence and a decoder produces the output sequence. Encoder layers produce encodings that capture which parts of the input are relevant to each other; the decoder uses that context to generate the output.
- Attention: instead of reading strictly word by word, the model works out which other words give each word its meaning. Self-attention computes a weight for how relevant each token is to every other token.
- Because it does not have to process tokens in order (unlike recurrent neural networks, RNNs), a transformer can process sequences in parallel, which makes training much faster.
- Training is semi-supervised: unsupervised pre-training on large unlabelled data, then supervised fine-tuning.
- Uses beyond translation: summarising documents, writing new text, playing chess, image processing.
- GPT-style models are autoregressive: they generate output one token at a time, each conditioned on the earlier ones.

**Common misconceptions.**
- "Translation is a word-for-word lookup." Word order and phrasing differ between languages, which is why sequence-to-sequence learning with attention is needed.
- "Transformers are only for language." They are also used for images and games.

**Business or accounting example.** A transformer model summarises a 40-page lease contract into the key terms an accountant needs for lease classification.

**Sources.**
- What are Transformers?, [00:01] (GPT, autoregressive), [01:03] to [03:03] (encoder, decoder, sequence-to-sequence), [03:03] (semi-supervised, RNN comparison), [04:04] (attention, parallel processing, applications)
- How Large Language Models Work, [02:04] to [03:07] (each word considered in relation to every other word)
- What is a Context Window?, [05:23] to [06:23] (self-attention weights)
