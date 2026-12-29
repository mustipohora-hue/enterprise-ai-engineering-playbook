# Cross-Border E-Commerce Costing, Multi-Platform Data Hubs & AI Automation Gate

A practical MIT-licensed engineering checklist for multi-store cross-border sellers replacing fragile margin spreadsheets and opaque ERP estimates with resumable, auditable costing pipelines and non-invasive supply-chain data hubs.

- **Canonical Guide (EN):** https://ai.gqming.com/en/insights/cross-border-ecommerce-costing-ai-automation/
- **Canonical Guide (ZH):** https://ai.gqming.com/insights/cross-border-ecommerce-costing-ai-automation/

---

## 1. Explicit Failure Nulls for Shipping & Fulfillment Lookups
- [ ] Shipping, carrier, and fulfillment fee lookups run on demand against live or controlled sources (never silently substituted with averages or stale cache on timeout).
- [ ] Timeouts, rate limits, and lookup errors leave fee fields **explicitly null** with structured failure reasons logged for audit and retry.
- [ ] Dimensional-weight SKUs and fee-sensitive items cannot appear artificially profitable due to fallback default values.

## 2. Three-Tier Margin Accounting Transparency
- [ ] Net-margin calculations do not collapse into a single opaque profit number.
- [ ] Outputs explicitly separate **Actual**, **Calibrated**, and **Estimated** margin columns with full fee lineage back to marketplace settlement rules and procurement lead times.
- [ ] Currency, commission, fulfillment, ad/promo, and return assumptions are versioned and visible alongside every row.

## 3. Resumable Batch Execution & Checkpoint Persistence
- [ ] Multi-thousand-SKU scraping, lookup, or costing batches persist progress via **SQLite/DB checkpoints** instead of in-memory state only.
- [ ] Network drops, API errors, or marketplace rate limits resume cleanly from the **exact interrupted SKU** without restarting from zero or duplicating prior writes.
- [ ] Retry policies apply bounded backoff and record per-SKU status (`succeeded`, `pending`, `failed_null`).

## 4. Three-Sheet Separated Output for Sign-Off
- [ ] Generated workbooks/exports strictly isolate raw inputs from sign-off numbers across three separated sheets: **Staging**, **Fee Detail**, and **Final**.
- [ ] Reviewers can trace any final margin number straight through Fee Detail back to Staging without mixing manual overrides into raw source data.
- [ ] Final export flags any SKU containing unresolved explicit nulls before purchasing or listing sign-off.

## 5. Non-Invasive ERP Bridge, L1 Prototype (2–3 Weeks) & 100% Source Ownership
- [ ] Existing commercial SaaS ERPs stay in place for standard order printing and warehouse scans; the custom costing and supply-chain hub bridges non-invasively via APIs and exports.
- [ ] **Step 1 (2–3 Weeks L1 Prototype):** Validate exact three-tier margin math against real store SKUs and fee formulas before full build commitment.
- [ ] **Step 2 (6–12 Weeks Data Hub):** Consolidate ERP and marketplace APIs into a conformed procurement–inventory–fulfillment–sales warehouse with proactive stockout alerts.
- [ ] **Step 3 (100% Source Ownership):** Operated under mutual NDA with handover of **100% readable source code, database schemas, and runbooks**.

---

*Related local tooling in this repository:* see `tools/rag-metadata-audit/` for a zero-dependency Python metadata audit pattern.
