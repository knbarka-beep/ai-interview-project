# Explainability (explainable AI, XAI)

**Core definition.** Explainable AI (XAI) is the set of methods that let humans understand how an AI model reaches its results, so they can trust (or challenge) them. Many models are black boxes: not even the engineers who built them can fully explain a specific result.

**How it works.**
- Example: a fraud-detection neural network flags a 100 dollar coffee-shop purchase. Without explanation, nobody can judge whether to deny it.
- Three main methods:
  - Prediction accuracy (technology requirement): run simulations and compare XAI output with the training data. Popular technique: LIME (Local Interpretable Model-agnostic Explanations), which explains individual classifier predictions.
  - Traceability (technology requirement): narrows the scope of rules and features. Technique: DeepLIFT (Deep Learning Important FeaTures), which compares each neuron's activation with a reference neuron to show links and dependencies.
  - Decision understanding (human need): educating teams to overcome distrust, for example a dashboard showing the main factors behind the fraud flag (amount, location) and how much they mattered, plus the minimum change that would flip the decision (a counterfactual: how much lower the amount would need to be).
- Beyond trust: troubleshooting and improving models by tracking deployment status, fairness, quality and drift. Drift means performance degrades over time because production data differs from training data; XAI can raise alerts (for example a surge of false-positive fraud alerts).
- Use cases: financial services, healthcare (diagnostics, image processing, drug approval), criminal justice (DNA analysis, crime forecasting).
- Explainability helps developers check the system works as intended, meet regulatory standards, and lets an affected person challenge a decision.
- Contrast: a business rules engine is explainable by design (the rule that fired is the explanation); deep learning is hard to decompose because of its many layers.

**Common misconceptions.**
- "If it is accurate, explanation is unnecessary." Regulators and affected customers need reasons, and drift can make an accurate model inaccurate later.
- "The developers can always explain it." For deep networks they often cannot, without XAI tools.

**Business or accounting example.** A bank's credit model rejects a small business loan. XAI shows that the debt-to-equity ratio drove the decision and that a 10% lower ratio would have meant approval, which the bank can tell the customer and its regulator.

**Sources.**
- What is Explainable AI?, [00:00] to [02:05] (black box, fraud example, XAI), [02:05] to [04:09] (prediction accuracy, LIME, traceability, DeepLIFT, decision understanding), [04:09] to [05:16] (dashboard, counterfactual, drift), [05:16] to [06:17] (use cases, regulation, right to challenge)
- AI Agents vs Business Rules, [04:18] (the rule is also the explanation)
- AI, Machine Learning, Deep Learning and Generative AI Explained, [05:06] (deep learning hard to decompose)
