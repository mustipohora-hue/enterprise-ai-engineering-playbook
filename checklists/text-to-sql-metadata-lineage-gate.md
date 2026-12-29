# Enterprise Text-to-SQL / NL2SQL Metadata Verification & Lineage Audit Gate

A practical MIT-licensed engineering checklist for preventing schema hallucinations, unsafe SQL execution, and silent documentation drift in production enterprise Text-to-SQL pipelines.

- **Canonical Guide (EN):** https://ai.gqming.com/en/insights/enterprise-text-to-sql-metadata-lineage-verification/
- **Canonical Guide (ZH):** https://ai.gqming.com/insights/enterprise-text-to-sql-metadata-lineage-verification/

---

## 1. Pre-Generation: Dynamic Schema Pruning & Ontology Binding
- [ ] Candidate tables are dynamically pruned by intent and caller RBAC scope (deprecated and staging/temp tables excluded).
- [ ] Business KPI definitions, aliases, entity grains, and mandatory exclusion filters are resolved from a versioned ontology dictionary.
- [ ] No full raw warehouse DDL dump is passed blindly into a single prompt.

## 2. Deterministic Live Metadata Coverage Check
- [ ] Hard code (zero LLM tokens) validates every requested table and column against the live catalog before SQL generation.
- [ ] Every requested metric/attribute is explicitly classified into **Direct Coverage**, **Computable Coverage**, or **True Gap**.
- [ ] **True Gap** items halt automatic generation and surface a structured clarification request rather than letting the model guess.

## 3. Post-Generation: AST Allowlist & Read-Only Sandbox
- [ ] SQL validation uses an **AST parser** (not regex filters) to enforce read-only `SELECT` statements.
- [ ] All CTEs, subqueries, and table aliases are expanded and verified against an RBAC-scoped table and column allowlist.
- [ ] Execution runs under a dedicated read-only database credential with explicit statement timeout and row-limit caps.

## 4. Bounded Self-Healing & Human Sign-Off
- [ ] Execution/syntax feedback retries are strictly bounded (no unbounded token loops).
- [ ] Ambiguous join paths or low-confidence metric mappings pause for engineer confirmation.
- [ ] Approved corrections are written back into the ontology dictionary and team Skills.

## 5. Post-Launch: Code-Reconciled Two-Layer Offline Data Lineage
- [ ] Lineage documentation is reconciled against actual code read/write paths, cache reuse branches, and commit/output conditions.
- [ ] **Layer 1 (Panorama):** Maps end-to-end business object handoffs.
- [ ] **Layer 2 (Node Detail):** Exposes per-node inputs, optional branches (fresh generation vs. cached reuse), and output routing in a self-contained offline artifact.

---

*Related local tooling in this repository:* see `tools/rag-metadata-audit/` for a zero-dependency Python metadata coverage audit reference.
