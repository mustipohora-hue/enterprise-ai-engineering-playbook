# RAG Metadata Coverage & Hallucination Audit CLI

Zero-dependency Python 3 utility to catch the three most common production RAG failures **before** you blame the LLM:

1. **Conflicting or expired document versions** (`doc_id` with multiple `active` versions, or past `expires_at` still active)
2. **Missing RBAC / permission metadata** (no `department`, `role`, or `access_tier` for retrieval-layer filtering)
3. **Fabricated citations & missed low-confidence refusals** (verifying `citation_ids` against actual `retrieved_ids`)

## Quickstart (3 seconds, no `pip install`)

```bash
python audit.py --chunks sample_chunks.json --answers sample_answers.json --as-of 2026-12-26
```

Machine-readable CI gate:

```bash
python audit.py --chunks your_chunks.csv --answers your_evals.json --format json --fail-on-issues
```

## Run Unit Tests

```bash
python -m unittest discover -s . -v
```

---

Part of the **[Enterprise AI & Data Engineering Playbook](https://github.com/mustipohora-hue/enterprise-ai-engineering-playbook)** maintained by [Gongqiao Software Engineering](https://ai.gqming.com/en/).
