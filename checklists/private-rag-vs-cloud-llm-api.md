# Checklist: Private On-Premise RAG vs. Cloud LLM API Selection

> Canonical guide: [Private RAG vs. Cloud LLM API](https://ai.gqming.com/en/insights/private-rag-vs-cloud-llm-api/) · Maintained by [Gongqiao Software Engineering](https://ai.gqming.com/en/)

Use this pre-build checklist before committing hardware capex or cloud API spend:

- [ ] **Classify data sensitivity per field** (PII, financials, proprietary rules) and isolate storage, ontology, vector index, and RBAC checks inside the private network.
- [ ] **Strip deterministic logic out of prompts** (schema verification, tiering, hard compliance filters) before benchmarking inference cost.
- [ ] **Measure traffic shape** (steady high-QPS vs. bursty low-QPS) separately per workflow node rather than applying one hosting tier globally.
- [ ] **Insert an OpenAI-compatible inference gateway** so L1 prototypes can transition to private open-weight models at L3 without application rewrites.
- [ ] **Compare 12–24 month lifecycle TCO** (`Initial Build + Compute/API Spend + Human QA Overhead + Model Ops & Upgrades`) on a fixed representative dataset.
