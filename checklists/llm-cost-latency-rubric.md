# Production LLM Token Cost & Voice Latency Evaluation Rubric

Source & full architectural deep-dive: [Production LLM Token Cost Governance — Gongqiao Engineering](https://ai.gqming.com/en/insights/llm-token-cost-governance/)

## 1. Pre-Launch Cost & Latency Engineering Checklist
- [ ] **Deterministic Pre-Filtering:** Customer tiering, schema checks, and compliance filtering run in code before constructing the prompt.
- [ ] **Stable Prefix Assembly:** Shared system instructions and domain rules are consolidated and frozen at the front of the prompt (zero volatile timestamps/UUIDs in the prefix) to maximize server-side prefix caching.
- [ ] **Dynamic Output Token Budgets:** Short interactive queries and deep analytical queries use distinct `max_tokens` limits.
- [ ] **Stage-Level Latency Telemetry:** Voice/chat pipelines log independent timers for `ASR EOS → Retrieval → LLM First Token (TTFT) → First TTS Audio Chunk`.
- [ ] **Batch + Live Reuse:** High-volume recurring profiles are pre-computed offline with per-record checkpoints and reused live whenever underlying inputs remain valid.
- [ ] **Budget Guardrails:** Concurrency admission, bounded retries, circuit breakers, and fail-fast upstream checks protect monthly inference caps.

## 2. Controlled Multi-Model Benchmark Matrix

Run identical real business inputs across candidate models and score each cell objectively:

| Evaluation Dimension | Weight | Candidate Model A | Candidate Model B | Candidate Model C |
| --- | --- | --- | --- | --- |
| Factual & Policy Accuracy | High | | | |
| Structural / JSON Integrity | High | | | |
| Time-to-First-Token (TTFT) | Medium–High | | | |
| Exception / Timeout Rate | High | | | |
| Unit Cost (with Prefix Cache Hit) | High | | | |
| Lifecycle TCO (`Build + Maintain + Upgrade`) | High | | | |
