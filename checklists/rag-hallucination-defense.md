# Four-Layer Production RAG & AI Agent Hallucination Defense Checklist

Source & full architectural deep-dive: [Four-Layer AI Hallucination Defense — Gongqiao Engineering](https://ai.gqming.com/en/insights/four-layer-ai-hallucination-defense/)

Use this pre-production gate before shipping any enterprise SQL agent, regulatory advisory bot, or internal RAG assistant.

## Layer 1: Ontology & Semantic Grounding
- [ ] Core business entities, attributes, relationships, and time grains are documented in a structured ontology (not only free-text PDFs).
- [ ] Ambiguous business terms (e.g., "active policy", "net revenue", "on-hand inventory") map to explicit filter predicates and exclusion rules.
- [ ] Every business concept binds to verified physical tables, columns, or authoritative policy section IDs.

## Layer 2: Tiered Retrieval & Reranking
- [ ] Exact identifier / code matching and alias dictionaries run before pure dense vector search.
- [ ] Retrieved chunks are deduplicated and reranked by authority level and version effective date.
- [ ] Conflicting or deprecated document versions are excluded from the retrieval index.

## Layer 3: Deterministic Code & Metadata Verification
- [ ] A deterministic tool queries the live metadata catalog to verify every referenced table and column exists.
- [ ] Field coverage, schema formats, RBAC access scopes, and hard compliance rules are validated in code (never via prompt-only instructions).
- [ ] Facts, rule-derived attributes, and LLM-generated wording are stored in separate structured fields.

## Layer 4: Human Gates & Continuous Skill Write-Back
- [ ] Low-confidence mappings, conflicting metric definitions, and write/mutation actions pause explicitly for human sign-off.
- [ ] Outputs pass three-tier acceptance: **Format Integrity → Factual Accuracy → Business Readiness**.
- [ ] Confirmed human corrections and code review findings are written back into the ontology and reusable engineering Skills.
