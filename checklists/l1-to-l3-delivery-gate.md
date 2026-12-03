# L1-to-L3 Custom Software & AI Delivery Gate Checklist

Source & full architectural deep-dive: [Three-Layer AI Software Delivery & Code Sovereignty — Gongqiao Engineering](https://ai.gqming.com/en/insights/three-layer-ai-delivery/)

## Layer 1 (L1): PoC & Complete Logic Gate
- [ ] End-to-end business routing, exception branches, and human–AI–code boundaries mapped before full build.
- [ ] Validated on representative real business samples (not synthetic toy examples).
- [ ] Business stakeholders and engineering leads formally sign off on metric definitions and scope.

## Layer 2 (L2): Workflow & Quality Verification Gate
- [ ] All edge cases tested against three acceptance criteria: **Format Integrity → Factual Accuracy → Business Readiness**.
- [ ] Ontology knowledge base, deterministic validators, and UI/API variable bindings verified under regression checks.

## Layer 3 (L3): Production Deployment & Sovereignty Handoff Gate
- [ ] Deployed cleanly to client's chosen environment (on-premise, private VPC, or air-gapped intranet) under mutual NDA.
- [ ] Rate limiting, circuit breaking, idempotent persistence, and checkpoint recovery verified.
- [ ] Outputs back-verified for equivalence against L2 baselines.
- [ ] **100% Asset Handoff Complete:** readable source code, route diagrams, DDL/migration scripts, deployment runbooks, review logs, reusable Skills, and internal team enablement workshops.
