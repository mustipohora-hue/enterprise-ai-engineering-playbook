# Financial & Insurance Data Engineering AI Agents & Hive-to-Doris Migration Gate

A practical MIT-licensed engineering checklist for regulated financial and insurance data teams eliminating hallucinated schemas, tribal metric drift, and repetitive manual Hive-to-Doris rewrites.

- **Canonical Guide (EN):** https://ai.gqming.com/en/insights/financial-data-agent-hive-doris-migration/
- **Canonical Guide (ZH):** https://ai.gqming.com/insights/financial-data-agent-hive-doris-migration/

---

## 1. Ontology & Live Metadata Coverage Audit
- [ ] Business phrasing across policies, claims, channels, and ledger reconciliation is mapped to canonical definitions in an ontology knowledge base (resolving tribal metric names and differing exclusions across lines of business).
- [ ] Deterministic code queries live catalog metadata before SQL drafting (zero blind LLM DDL guesses).
- [ ] Every requested field and metric is explicitly classified into **Direct Coverage**, **Computable Coverage**, or **Missing** with source lineage attached.
- [ ] Missing fields or ambiguous join grains halt automated generation and surface for engineer review rather than allowing hallucinated columns.

## 2. Five-Stage Cross-Domain Modeling & Five-Artifact Pipeline
- [ ] Cross-domain modeling enforces deterministic 5-stage decomposition: **source**, **scope**, **dimensions**, **grain aggregation**, and **verified merge**.
- [ ] Warehouse layers adhere to **ODS–DWD–DIM–DWS–ADS** conventions with explicit table grain and regulatory constraints preserved.
- [ ] Each requirement produces the full five-artifact deliverable set: **Requirement Spec**, **Coverage Matrix**, **Detailed Design**, **Executable SQL**, and **Review Report** (plus updated team Skill).

## 3. Deterministic Hive-to-Doris Migration Gate
- [ ] Legacy Hive metadata is read through a standardized migration Skill to generate Doris DDL and sync jobs (no copy-paste manual rewriting).
- [ ] Type mappings, partitioning, distribution/bucketing keys, and scheduler parameters are validated deterministically against fixed conversion rules.
- [ ] Date boundaries, decimal precision, and key row/metric totals are reconciled between legacy Hive outputs and target Doris tables before cutover.

## 4. Gate Review & Team Skill Writeback
- [ ] Automated checks verify SQL syntax and live schema existence before human review.
- [ ] Low-confidence mappings, complex exclusion rules, and regulatory constraints pause for explicit engineer sign-off.
- [ ] Approved review fixes are written back into versioned team Skills so future reports and migrations reuse verified patterns.

## 5. Private L1 Pilot (2–3 Weeks) & 100% Source Sovereignty
- [ ] **Phase 1 (2–3 Weeks L1 Pilot):** Validate the full five-artifact pipeline inside the intranet on 1–2 complex policy/claims reports plus a representative Hive-to-Doris migration batch using live or anonymized catalog metadata.
- [ ] **Phase 2 (6–12 Weeks Production Rollout):** Expand ontology coverage and integrate with internal CI and schedulers only after L1 accuracy gates pass.
- [ ] Delivery runs under mutual NDA and hands over **100% unencrypted readable source code, Doris DDL templates, and reusable team Skills** with zero vendor lock-in.

---

*Related local tooling in this repository:* see `tools/rag-metadata-audit/` for a zero-dependency Python metadata coverage audit reference.
