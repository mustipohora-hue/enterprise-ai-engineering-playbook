# Enterprise AI & Data Engineering Playbook (Open-Source Blueprints)

> Maintained by **[Gongqiao Software Engineering (工巧软件工程)](https://ai.gqming.com/en/)** — Production AI agents, ontology-backed RAG, five-layer data warehouses (Hive + Doris), and L1-to-L3 enterprise software delivery.

This repository provides vendor-neutral, battle-tested engineering checklists, governance matrices, and evaluation rubrics distilled from regulated production deployments across financial services, insurance, chain retail supply chains, and EV mobility platforms.

## What's Inside

| Blueprint | Problem Solved | Deep-Dive Reference |
| --- | --- | --- |
| [`checklists/rag-hallucination-defense.md`](./checklists/rag-hallucination-defense.md) | Eliminating fabricated SQL fields, conflicting metrics, and unverified RAG answers | [Four-Layer AI Hallucination Defense](https://ai.gqming.com/en/insights/four-layer-ai-hallucination-defense/) |
| [`checklists/llm-cost-latency-rubric.md`](./checklists/llm-cost-latency-rubric.md) | Controlling monthly LLM API TCO and voice AI time-to-first-token (TTFT) | [Production LLM Token Cost Governance](https://ai.gqming.com/en/insights/llm-token-cost-governance/) |
| [`checklists/five-layer-warehouse-qa.md`](./checklists/five-layer-warehouse-qa.md) | Standardizing ODS–DWD–DIM–DWS–ADS modeling and Hive + Doris serving | [Five-Layer Data Warehouse & Hive + Doris Guide](https://ai.gqming.com/en/insights/hive-doris-data-platform/) |
| [`checklists/l1-to-l3-delivery-gate.md`](./checklists/l1-to-l3-delivery-gate.md) | De-risking custom software builds with L1 prototypes and 100% code sovereignty | [Three-Layer AI Software Delivery](https://ai.gqming.com/en/insights/three-layer-ai-delivery/) |
| [`checklists/text-to-sql-metadata-lineage-gate.md`](./checklists/text-to-sql-metadata-lineage-gate.md) | Preventing fabricated Text-to-SQL fields via live metadata verification, AST whitelists, and offline lineage checks | [Enterprise Text-to-SQL & Metadata Lineage](https://ai.gqming.com/en/insights/enterprise-text-to-sql-metadata-lineage-verification/) |
| [`checklists/private-rag-vs-cloud-llm-api.md`](./checklists/private-rag-vs-cloud-llm-api.md) | Choosing between private on-premise RAG and cloud LLM APIs using hybrid routing and 12–24 month TCO | [Private RAG vs. Cloud LLM API](https://ai.gqming.com/en/insights/private-rag-vs-cloud-llm-api/) |
| [`checklists/custom-enterprise-software-vs-saas-tco.md`](./checklists/custom-enterprise-software-vs-saas-tco.md) | Evaluating build vs. buy with 24–36 month lifecycle TCO, data sovereignty, and non-invasive ERP/CRM bridging | [Custom Enterprise Software vs. SaaS TCO](https://ai.gqming.com/en/insights/custom-enterprise-software-vs-saas-tco/) |
| [`checklists/financial-data-agent-hive-doris-migration.md`](./checklists/financial-data-agent-hive-doris-migration.md) | Eliminating hallucinated financial/insurance SQL and manual DDL rewrites during Hive-to-Doris migration | [Financial & Insurance Data Agent & Hive-to-Doris Guide](https://ai.gqming.com/en/insights/financial-data-agent-hive-doris-migration/) |
| [`checklists/cross-border-ecommerce-costing-ai-automation.md`](./checklists/cross-border-ecommerce-costing-ai-automation.md) | Preventing silent margin distortion with explicit failure nulls, three-tier costing, and SQLite checkpoints | [Cross-Border E-Commerce Costing & Data Hub Guide](https://ai.gqming.com/en/insights/cross-border-ecommerce-costing-ai-automation/) |

## Runnable Engineering Tools

- **[`tools/rag-metadata-audit/`](./tools/rag-metadata-audit/)**: Zero-dependency Python 3 CLI that audits RAG chunk inventories (`.json` / `.csv`) for conflicting/expired versions and missing RBAC tags, and checks LLM evaluation answers for fabricated citations and missed low-confidence refusals.
  ```bash
  python tools/rag-metadata-audit/audit.py --chunks tools/rag-metadata-audit/sample_chunks.json --answers tools/rag-metadata-audit/sample_answers.json --as-of 2026-12-26
  ```

## Core Architectural Principles

1. **Never rely on raw prompts for deterministic facts.** Verify database schemas, RBAC permissions, tiering rules, and compliance boundaries in deterministic code before generation.
2. **Design for prefix caching and batch reuse before launch.** Stable prompt prefixes + offline checkpointed batch pre-generation prevent runaway inference bills.
3. **Make data warehouses AI-ready by construction.** Conformed dimensions, explicit record grain, and column lineage power both executive BI and hallucination-resistant data agents.
4. **Prototype-first with zero vendor lock-in.** Validate end-to-end routing on real samples (L1) before scaling engineering, and hand over 100% readable source code, docs, and Skills.

## Full Bilingual References & Anonymized Case Archive

- **Global English Site:** https://ai.gqming.com/en/
- **Chinese Site (简体中文):** https://ai.gqming.com/
- **10 Anonymized Production Case Studies:** https://ai.gqming.com/en/cases/
- **Architecture Insights:** https://ai.gqming.com/en/insights/
- **Group Portal:** https://www.gqming.com/
- **Contact:** `ai@gqming.com`

## License

MIT License — free to adapt for your internal engineering standards with attribution.
