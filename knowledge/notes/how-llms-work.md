# How LLMs work

**Core definition.** A large language model (LLM) is a foundation model specialised for text and text-like data such as code. It is a neural network (for GPT, a transformer) trained on a very large text corpus to predict the next token. "Large" refers both to the data (terabytes to petabytes of text) and to the parameter count (GPT-3: 175 billion parameters, 45 TB of training data).

**How it works.**
- An LLM is the product of three things: data, architecture and training.
- Pre-training: the model reads text and learns to predict the next word. It starts with random guesses ("the sky is bug") and adjusts its parameters after each error until predictions become reliable ("the sky is blue").
- A parameter is a value the model adjusts while it learns; more parameters allow more complex behaviour.
- Fine-tuning: a smaller, task-specific dataset turns the general model into a specialist, for example a helpful assistant.
- Karpathy's three stages: pre-training on filtered internet text produces a "base model" that is an internet document simulator; supervised fine-tuning on human-written example conversations produces an assistant; reinforcement learning then improves it by practising problems and reinforcing what works.
- Text is split into tokens; the network takes a window of tokens and outputs probabilities for the next one. Generation (inference) samples one token at a time and appends it, so output is stochastic.

**Common misconceptions.**
- "It looks facts up in a database." No: it produces a statistically likely continuation. Knowledge lives in the parameters as a lossy compression of the training data.
- "Bigger always means better." Size raises capability but also cost, and size alone does not make outputs true.

**Business or accounting example.** A finance team uses an LLM chatbot to answer routine supplier questions about payment status, freeing staff for complex disputes. The answers still have to be grounded in the ledger, because the model only predicts plausible text.

**Sources.**
- How Large Language Models Work, [00:00] to [04:13] (foundation model, data, architecture, training, fine-tuning, business uses)
- Deep Dive into LLMs like ChatGPT (Karpathy), [01:02] (pre-training data), [08:10] to [14:19] (tokenization), [26:30] to [29:37] (inference, sampling), [49:59] (knowledge in parameters), [146:45] (three stages compared to textbooks: exposition, worked solutions, practice problems)
- Anthropic Academy, How AI Gets Its Character and Next Token Prediction lessons
