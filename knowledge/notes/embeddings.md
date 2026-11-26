# Embeddings

**Core definition.** A word embedding represents a word as a numeric vector so that semantic relationships are preserved: words with similar meanings sit close together, and the distance and direction between vectors encode how similar they are.

**How it works.**
- Why numbers: most machine learning algorithms cannot process raw text; they need numeric input.
- Training: a model reads a large corpus (for example all of Wikipedia). Preprocessing includes tokenization and removing stopwords and punctuation. A sliding context window picks target and context words, and the model learns to predict words from their context, which pulls similar words together in vector space.
- Toy example: in three dimensions "apple" and "orange" are close, while "happy" and "sad" point in opposite directions. Real embeddings have hundreds of dimensions.
- Frequency-based embeddings, for example TF-IDF (term frequency, inverse document frequency): high scores for words frequent in one document but rare across the corpus ("espresso" in a coffee document); low scores for "the" and "and".
- Prediction-based embeddings capture context: "dog" becomes associated with "bark", "wag" and "tail". Word2vec (Google, 2013) has two architectures: CBOW predicts a target word from its context; skip-gram predicts the context from the target word. GloVe (Stanford, 2014) uses co-occurrence statistics across the whole corpus.
- Contextual embeddings (transformers): the vector for a word changes with its context, so "bank" in "deposit money at the bank" differs from "the bank of a river". Classic embeddings give each word one fixed vector.

**Applications.** Text classification (spam detection, topic categorisation), named entity recognition (people, places, organisations), word similarity and analogies (king is to queen as man is to woman), question answering, clustering and recommending similar documents. Embeddings are also what vector databases store and search.

**Common misconceptions.**
- "One word, one meaning, one vector." That is only true for static embeddings; transformers use contextual ones.
- "Embeddings store the text." They store a numeric representation of meaning; similarity is measured between vectors.

**Business or accounting example.** Embedding all past supplier invoices lets a system find invoices that are semantically similar to a new one (same service described in different words), helping to spot duplicate payments.

**Sources.**
- What are Word Embeddings?, [00:00] (definition, why numbers), [01:02] to [02:04] (applications), [02:04] to [03:05] (training, toy example), [04:06] to [05:09] (TF-IDF), [05:09] to [06:10] (prediction-based, word2vec, GloVe), [07:13] (contextual embeddings)
- What is a Vector Database?, [01:01] to [02:03] (vectors and embeddings)
