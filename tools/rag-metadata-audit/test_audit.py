"""Unit tests for the zero-dependency RAG metadata audit CLI."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import audit  # noqa: E402


class RagMetadataAuditTest(unittest.TestCase):
    def test_chunk_audit_catches_conflicts_expiry_and_missing_tags(self) -> None:
        chunks = audit.load_chunks(HERE / "sample_chunks.json")
        report = audit.audit_chunks(chunks, as_of=date(2026, 12, 26))

        self.assertEqual(report["total_chunks"], 5)
        self.assertEqual(len(report["conflicting_active_versions"]), 1)
        self.assertEqual(report["conflicting_active_versions"][0]["doc_id"], "travel-expense-policy")
        self.assertEqual(len(report["expired_active"]), 1)
        self.assertEqual(report["expired_active"][0]["chunk_id"], "POL-TRV-2024-03")
        self.assertEqual(len(report["missing_rbac_meta"]), 1)
        self.assertEqual(report["missing_rbac_meta"][0]["chunk_id"], "HR-COMP-012")
        self.assertEqual(len(report["missing_version_meta"]), 1)
        self.assertEqual(report["missing_version_meta"][0]["chunk_id"], "LEGACY-MISC-04")

    def test_answer_audit_catches_fabricated_ungrounded_and_missed_refusal(self) -> None:
        answers = audit.load_answers(HERE / "sample_answers.json")
        report = audit.audit_answers(answers, confidence_threshold=0.65)

        self.assertEqual(report["total_answers"], 5)
        self.assertEqual(report["proper_refusals"], 1)
        self.assertEqual(len(report["fabricated_citations"]), 1)
        self.assertEqual(report["fabricated_citations"][0]["id"], "eval-002")
        self.assertEqual(len(report["missed_refusals"]), 1)
        self.assertEqual(report["missed_refusals"][0]["id"], "eval-003")
        self.assertEqual(len(report["ungrounded_answers"]), 1)
        self.assertEqual(report["ungrounded_answers"][0]["id"], "eval-005")

    def test_cli_json_and_fail_on_issues(self) -> None:
        proc = subprocess.run(
            [
                sys.executable,
                str(HERE / "audit.py"),
                "--chunks",
                str(HERE / "sample_chunks.json"),
                "--answers",
                str(HERE / "sample_answers.json"),
                "--as-of",
                "2026-12-26",
                "--format",
                "json",
                "--fail-on-issues",
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 1)
        payload = json.loads(proc.stdout)
        self.assertGreater(payload["chunks"]["issue_count"], 0)
        self.assertGreater(payload["answers"]["issue_count"], 0)

    def test_clean_fixture_passes(self) -> None:
        clean_chunks = [
            {
                "chunk_id": "C1",
                "doc_id": "policy-a",
                "version": "1.0",
                "status": "active",
                "effective_date": "2026-01-01",
                "department": "legal",
            }
        ]
        clean_answers = [
            {
                "id": "Q1",
                "top_score": 0.92,
                "retrieved_ids": ["C1"],
                "citation_ids": ["C1"],
                "refused": False,
            }
        ]
        self.assertEqual(audit.audit_chunks(clean_chunks, as_of=date(2026, 12, 26))["issue_count"], 0)
        self.assertEqual(audit.audit_answers(clean_answers)["issue_count"], 0)


if __name__ == "__main__":
    unittest.main()
