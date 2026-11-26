# Vector databases

**Core definition.** A vector database stores data as vectors (numeric arrays, created as embeddings) so it can search by similarity of meaning rather than by exact matches. It is the newest step after SQL (structured tables), NoSQL (unstructured documents) and graph databases (nodes and relationships).

**How it works.**
- Any complex object (text, documents, images, audio) is turned into a numeric representation, a vector.
- Embeddings are many vectors held in a multi-dimensional format and grouped so related items sit near each other.
- Queries compare vectors, so the database returns items that are semantically similar, not just keyword matches.
- Benefits named in the video: flexibility (ingest any unstructured data type without heavy preparation), scalability (millions or billions of vectors), and speed (indexed vectors allow low-latency queries).
- Use cases: chatbots and natural language processing (knowing that "car" relates to "engine"), image and video recognition, voice recognition, similarity search and recommendation engines.
- Architecture advice: polyglot persistence, meaning vector databases sit next to other databases rather than replacing them.
- In agent systems, vector databases hold long-term memory (user preferences, past interactions) and the knowledge chunks that RAG retrieves.

**Common misconceptions.**
- "A vector database replaces SQL." It complements it; structured transactional data still belongs in relational databases.
- "Similarity search finds the exact answer." It finds what is close in meaning, which can still be wrong or irrelevant.

**Business or accounting example.** A firm puts all internal accounting policies and past audit memos into a vector database; an assistant retrieves the three most relevant passages when a staff member asks how to treat a software licence.

**Sources.**
- What is a Vector Database?, [00:00] to [01:01] (SQL, NoSQL, graph, vector), [01:01] to [03:04] (vectors and embeddings), [03:04] to [04:07] (use cases), [05:08] to [07:10] (flexibility, scalability, speed, polyglot)
- Context Engineering vs. Prompt Engineering, [04:06] (long-term memory in vector databases)
- What are Word Embeddings?, [02:04] (similar documents, recommendations)
