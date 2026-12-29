#!/usr/bin/env python3
"""Zero-dependency RAG metadata coverage and hallucination guardrail auditor.

Audits chunk inventories (JSON or CSV) for:
  1. Missing version / status / effective_date metadata
  2. Conflicting active versions sharing the same doc_id
  3. Expired or deprecated documents still marked active
  4. Missing RBAC / permission metadata (department, role, or access_tier)

Optionally audits LLM evaluation answers (JSON) for:
  5. Fabricated or ungrounded citation_ids not present in retrieved_ids
  6. Missed low-confidence refusals (answer emitted below threshold)

Maintained by Gongqiao Software Engineering: https://ai.gqming.com/en/
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path
from typing import Any


REQUIRED_VERSION_FIELDS = ("doc_id", "version", "status", "effective_date")
RBAC_FIELDS = ("department", "role", "access_tier")
ACTIVE_STATUSES = {"active", "published", "effective"}


def _parse_iso_date(raw: Any) -> date | None:
    if not raw or not isinstance(raw, str):
        return None
    text = raw.strip()[:10]
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def load_chunks(path: Path) -> list[dict[str, Any]]:
    suffix = path.suffix.lower()
    if suffix == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            raise ValueError("Chunks JSON must be a list of objects.")
        return [dict(item) for item in data]
    if suffix == ".csv":
        with path.open("r", encoding="utf-8-sig", newline="") as fh:
            return [dict(row) for row in csv.DictReader(fh)]
    raise ValueError(f"Unsupported chunks format: {suffix} (expected .json or .csv)")


def load_answers(path: Path) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("Answers JSON must be a list of objects.")
    return [dict(item) for item in data]


def audit_chunks(
    chunks: list[dict[str, Any]],
    as_of: date | None = None,
) -> dict[str, Any]:
    today = as_of or date.today()
    missing_version_meta: list[dict[str, Any]] = []
    missing_rbac_meta: list[dict[str, Any]] = []
    expired_active: list[dict[str, Any]] = []
    active_versions_by_doc: dict[str, set[str]] = defaultdict(set)

    for idx, chunk in enumerate(chunks):
        chunk_id = str(chunk.get("chunk_id") or chunk.get("id") or f"row-{idx + 1}")
        missing_fields = [
            f for f in REQUIRED_VERSION_FIELDS if not str(chunk.get(f) or "").strip()
        ]
        if missing_fields:
            missing_version_meta.append(
                {"chunk_id": chunk_id, "missing": missing_fields}
            )

        has_rbac = any(str(chunk.get(f) or "").strip() for f in RBAC_FIELDS)
        if not has_rbac:
            missing_rbac_meta.append({"chunk_id": chunk_id})

        status = str(chunk.get("status") or "").strip().lower()
        doc_id = str(chunk.get("doc_id") or "").strip()
        version = str(chunk.get("version") or "").strip()
        expires_at = _parse_iso_date(chunk.get("expires_at") or chunk.get("expiry_date"))

        if status in ACTIVE_STATUSES:
            if doc_id and version:
                active_versions_by_doc[doc_id].add(version)
            if expires_at and expires_at < today:
                expired_active.append(
                    {
                        "chunk_id": chunk_id,
                        "doc_id": doc_id,
                        "version": version,
                        "expires_at": expires_at.isoformat(),
                    }
                )

    conflicting_active_versions = [
        {"doc_id": doc_id, "active_versions": sorted(versions)}
        for doc_id, versions in sorted(active_versions_by_doc.items())
        if len(versions) > 1
    ]

    total = len(chunks)
    rbac_covered = total - len(missing_rbac_meta)
    version_covered = total - len(missing_version_meta)
    issue_count = (
        len(missing_version_meta)
        + len(missing_rbac_meta)
        + len(expired_active)
        + len(conflicting_active_versions)
    )

    return {
        "total_chunks": total,
        "version_coverage_pct": round((version_covered / total) * 100, 1) if total else 100.0,
        "rbac_coverage_pct": round((rbac_covered / total) * 100, 1) if total else 100.0,
        "missing_version_meta": missing_version_meta,
        "missing_rbac_meta": missing_rbac_meta,
        "expired_active": expired_active,
        "conflicting_active_versions": conflicting_active_versions,
        "issue_count": issue_count,
    }


def audit_answers(
    answers: list[dict[str, Any]],
    confidence_threshold: float = 0.65,
) -> dict[str, Any]:
    fabricated_citations: list[dict[str, Any]] = []
    ungrounded_answers: list[dict[str, Any]] = []
    missed_refusals: list[dict[str, Any]] = []
    proper_refusals = 0

    for idx, row in enumerate(answers):
        qid = str(row.get("id") or f"q-{idx + 1}")
        retrieved = {str(x).strip() for x in (row.get("retrieved_ids") or []) if str(x).strip()}
        cited = [str(x).strip() for x in (row.get("citation_ids") or []) if str(x).strip()]
        refused = bool(row.get("refused", False))
        score_raw = row.get("top_score")
        score = float(score_raw) if score_raw is not None else None

        if refused:
            proper_refusals += 1
            continue

        if score is not None and score < confidence_threshold:
            missed_refusals.append(
                {
                    "id": qid,
                    "top_score": score,
                    "threshold": confidence_threshold,
                }
            )

        bad_cites = [cid for cid in cited if cid not in retrieved]
        if bad_cites:
            fabricated_citations.append({"id": qid, "invalid_citations": bad_cites})
        elif not cited:
            ungrounded_answers.append({"id": qid})

    total = len(answers)
    non_refused = total - proper_refusals
    issue_count = len(fabricated_citations) + len(ungrounded_answers) + len(missed_refusals)
    hallucination_risk_pct = (
        round(((len(fabricated_citations) + len(ungrounded_answers)) / non_refused) * 100, 1)
        if non_refused
        else 0.0
    )

    return {
        "total_answers": total,
        "proper_refusals": proper_refusals,
        "refusal_rate_pct": round((proper_refusals / total) * 100, 1) if total else 0.0,
        "hallucination_risk_pct": hallucination_risk_pct,
        "fabricated_citations": fabricated_citations,
        "ungrounded_answers": ungrounded_answers,
        "missed_refusals": missed_refusals,
        "issue_count": issue_count,
    }


def render_markdown(
    chunk_report: dict[str, Any],
    answer_report: dict[str, Any] | None = None,
) -> str:
    lines: list[str] = [
        "# RAG Metadata Coverage & Hallucination Audit Report",
        "",
        "## 1. Chunk Inventory Hygiene",
        "",
        "| Metric | Value |",
        "| :--- | :--- |",
        f"| Total Chunks Audited | {chunk_report['total_chunks']} |",
        f"| Version Metadata Coverage | {chunk_report['version_coverage_pct']}% |",
        f"| RBAC / Permission Tag Coverage | {chunk_report['rbac_coverage_pct']}% |",
        f"| Conflicting Active Versions (`doc_id`) | {len(chunk_report['conflicting_active_versions'])} |",
        f"| Expired Chunks Still Active | {len(chunk_report['expired_active'])} |",
        "",
    ]

    if chunk_report["conflicting_active_versions"]:
        lines.append("### Conflicting Active Versions")
        for item in chunk_report["conflicting_active_versions"]:
            versions = ", ".join(item["active_versions"])
            lines.append(f"- `{item['doc_id']}` has multiple active versions: {versions}")
        lines.append("")

    if chunk_report["expired_active"]:
        lines.append("### Expired Chunks Still Marked Active")
        for item in chunk_report["expired_active"]:
            lines.append(
                f"- `{item['chunk_id']}` (`{item['doc_id']}` v{item['version']}) expired on `{item['expires_at']}`"
            )
        lines.append("")

    if chunk_report["missing_version_meta"]:
        lines.append("### Missing Version Metadata")
        for item in chunk_report["missing_version_meta"]:
            lines.append(f"- `{item['chunk_id']}` missing: {', '.join(item['missing'])}")
        lines.append("")

    if chunk_report["missing_rbac_meta"]:
        lines.append("### Missing RBAC / Permission Tags")
        for item in chunk_report["missing_rbac_meta"]:
            lines.append(f"- `{item['chunk_id']}` lacks `department`, `role`, or `access_tier`")
        lines.append("")

    if answer_report is not None:
        lines.extend(
            [
                "## 2. Citation Integrity & Refusal Gate Audit",
                "",
                "| Metric | Value |",
                "| :--- | :--- |",
                f"| Total Evaluated Answers | {answer_report['total_answers']} |",
                f"| Proper Refusals | {answer_report['proper_refusals']} ({answer_report['refusal_rate_pct']}%) |",
                f"| Ungrounded / Fabricated Citation Risk | {answer_report['hallucination_risk_pct']}% |",
                f"| Missed Low-Confidence Refusals | {len(answer_report['missed_refusals'])} |",
                "",
            ]
        )
        if answer_report["fabricated_citations"]:
            lines.append("### Fabricated Citations (Not in `retrieved_ids`)")
            for item in answer_report["fabricated_citations"]:
                lines.append(
                    f"- `{item['id']}` cited unknown ID(s): {', '.join(item['invalid_citations'])}"
                )
            lines.append("")
        if answer_report["ungrounded_answers"]:
            lines.append("### Ungrounded Answers (Missing Citations)")
            for item in answer_report["ungrounded_answers"]:
                lines.append(f"- `{item['id']}` emitted an answer with zero citations")
            lines.append("")
        if answer_report["missed_refusals"]:
            lines.append("### Missed Low-Confidence Refusals")
            for item in answer_report["missed_refusals"]:
                lines.append(
                    f"- `{item['id']}` answered with `top_score={item['top_score']}` (< threshold `{item['threshold']}`)"
                )
            lines.append("")

    total_issues = chunk_report["issue_count"] + (answer_report["issue_count"] if answer_report else 0)
    status = "PASS (0 issues)" if total_issues == 0 else f"ACTION REQUIRED ({total_issues} issue(s))"
    lines.extend(
        [
            f"**Overall Status:** {status}",
            "",
            "---",
            "*Generated by Gongqiao RAG Audit Checklist — https://ai.gqming.com/en/*",
        ]
    )
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit RAG chunk metadata coverage and answer citation integrity."
    )
    parser.add_argument("--chunks", required=True, type=Path, help="Path to chunks JSON or CSV file.")
    parser.add_argument("--answers", type=Path, help="Optional path to evaluation answers JSON file.")
    parser.add_argument(
        "--confidence-threshold",
        type=float,
        default=0.65,
        help="Minimum top_score required before answering instead of refusing (default: 0.65).",
    )
    parser.add_argument(
        "--as-of",
        type=str,
        default=None,
        help="Reference ISO date YYYY-MM-DD for expiry checks (default: today).",
    )
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Output format (default: markdown).",
    )
    parser.add_argument(
        "--fail-on-issues",
        action="store_true",
        help="Exit with code 1 when any audit issue is detected.",
    )
    args = parser.parse_args(argv)

    as_of = _parse_iso_date(args.as_of) if args.as_of else date.today()
    if args.as_of and as_of is None:
        parser.error("--as-of must be a valid YYYY-MM-DD date.")

    chunk_report = audit_chunks(load_chunks(args.chunks), as_of=as_of)
    answer_report = (
        audit_answers(load_answers(args.answers), confidence_threshold=args.confidence_threshold)
        if args.answers
        else None
    )

    if args.format == "json":
        payload: dict[str, Any] = {"chunks": chunk_report}
        if answer_report is not None:
            payload["answers"] = answer_report
        sys.stdout.write(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    else:
        sys.stdout.write(render_markdown(chunk_report, answer_report))

    total_issues = chunk_report["issue_count"] + (answer_report["issue_count"] if answer_report else 0)
    if args.fail_on_issues and total_issues > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
