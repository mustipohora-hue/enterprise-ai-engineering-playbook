# Five-Layer Data Warehouse (ODS–ADS) & Hive + Doris QA Checklist

Source & full architectural deep-dive: [Five-Layer Data Warehouse & Hive + Doris Architecture — Gongqiao Engineering](https://ai.gqming.com/en/insights/hive-doris-data-platform/)

## 1. Layer Discipline
- [ ] **ODS:** Source-aligned raw snapshots with ingestion batch metadata; no silent semantic rewriting.
- [ ] **DWD:** Explicit record grain and primary keys enforced; fan-out join duplication prevented via automated row-count reconciliation.
- [ ] **DIM:** Conformed dimensions (product, store, channel, customer, asset, calendar) shared across upstream and downstream domains.
- [ ] **DWS:** Existing summary tables audited for coverage before creating new rollups.
- [ ] **ADS:** Curated serving tables synced cleanly to OLAP (e.g., Apache Doris) with explicit SLA contracts.

## 2. Complex Reporting Five-Stage Refactoring
Replace monolithic nested SQL scripts with five independently auditable stages:
1. **Source Assembly** (explicit source tables & partitions)
2. **Scope Filtering** (verified effective dates & status predicates)
3. **Dimension Enrichment** (conformed dimension joins with null checks)
4. **Target-Grain Aggregation** (explicit grouping keys & precision rules)
5. **Verified Merge** (automated cross-stage reconciliation totals)

## 3. AI-Ready Metadata Readiness
- [ ] Every core DWD/DWS/ADS table documents business owner, grain, metric formula, and known exclusions.
- [ ] Column-level lineage and business alias mappings are accessible via a deterministic catalog API for AI Data Agents.
