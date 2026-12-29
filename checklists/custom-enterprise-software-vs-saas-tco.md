# Checklist: Custom Enterprise Software vs. Off-the-Shelf SaaS (Buy vs. Build Gate)

> Canonical guide: [Custom Enterprise Software vs. SaaS TCO](https://ai.gqming.com/en/insights/custom-enterprise-software-vs-saas-tco/) · Maintained by [Gongqiao Software Engineering](https://ai.gqming.com/en/)

Use this pre-procurement checklist before locking into multi-year SaaS contracts or greenlighting a custom engineering build:

- [ ] **Classify workflows into Commodity vs. Differentiating:** Keep standard back-office tasks (payroll, routine email, general bookkeeping) on SaaS; isolate proprietary pricing, approvals, reconciliation, and compliance rules for owned architecture.
- [ ] **Model 24–36 month lifecycle TCO:** Compare compounding SaaS per-seat fees + integration surcharges + manual spreadsheet workarounds against `Initial Build + Ongoing Maintenance + Future Upgrades`.
- [ ] **Verify data sovereignty & AI-readiness:** Confirm whether schemas, RBAC rules, PII redaction, and column-level lineage can live inside your private VPC/intranet to power enterprise RAG and AI agents.
- [ ] **Prefer non-invasive bridging over rip-and-replace:** Connect existing ERP/CRM SaaS via clean API contracts while building custom orchestration, five-layer data warehouses, and AI hubs incrementally.
- [ ] **Require L1 prototype validation and 100% source handoff:** Validate core business logic on real samples before full build, and enforce mutual NDA plus unencrypted source code, DDL scripts, runbooks, and Skill handoff.
