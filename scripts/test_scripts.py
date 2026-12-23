#!/usr/bin/env python3
"""Unit tests for verify_vault.py and index_vault.py (01-99 domain architecture)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from index_vault import write_index_if_changed
from verify_vault import parse_frontmatter, verify


class VaultScriptsTest(unittest.TestCase):
    def make_vault(self, tmp: Path) -> None:
        for folder in (
            "01 Professional/Projects",
            "01 Professional/Tasks",
            "01 Professional/Info",
            "02 Personal/Projects",
            "02 Personal/Ideas",
            "02 Personal/Tasks",
            "03 Learning/Knowledge",
            "03 Learning/Sources",
            "04 Daily",
            "05 Inbox",
            "99 System/Templates",
        ):
            (tmp / folder).mkdir(parents=True, exist_ok=True)

    def test_mixed_quote_date_comparison(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "03 Learning/Knowledge/Topic.md").write_text(
                '---\ntype: knowledge\nareas:\n  - Machine Learning\ncreated: 2026-11-02\nupdated: "2026-12-02"\nlearning_status: unassessed\nintent: reference\n---\n\n# Topic\n',
                encoding="utf-8",
            )
            errors, warnings, _ = verify(root)
            self.assertEqual(errors, [])
            self.assertEqual(warnings, [])

    def test_inverted_dates_detected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "03 Learning/Knowledge/Topic.md").write_text(
                '---\ntype: knowledge\nareas: [ML]\ncreated: "2026-12-10"\nupdated: 2026-12-01\nlearning_status: unassessed\nintent: reference\n---\n\n# Topic\n',
                encoding="utf-8",
            )
            errors, _, _ = verify(root)
            self.assertTrue(any("earlier than created" in e for e in errors))

    def test_broken_anchor_and_escaped_table_link(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "03 Learning/Knowledge/Target.md").write_text(
                "---\ntype: knowledge\nareas: [ML]\ncreated: 2026-12-01\nupdated: 2026-12-01\nlearning_status: unassessed\nintent: reference\n---\n\n# Target\n\n## Real Section\nBody.\n",
                encoding="utf-8",
            )
            (root / "03 Learning/Knowledge/Origin.md").write_text(
                "---\ntype: knowledge\nareas: [ML]\ncreated: 2026-12-01\nupdated: 2026-12-01\nlearning_status: unassessed\nintent: reference\n---\n\n# Origin\n\n[[Target#Real Section]] and [[Target\\|Table Alias]] and [[Target#Missing]].\n",
                encoding="utf-8",
            )
            errors, _, _ = verify(root)
            self.assertEqual(len(errors), 1)
            self.assertIn("broken anchor: Target#Missing", errors[0])

    def test_wip_limit_and_area_inconsistency_warnings(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            for i in range(4):
                (root / f"01 Professional/Tasks/Task {i}.md").write_text(
                    f"---\ntype: task\ndone: false\nstatus: in_focus\npriority: P1\nscope: work\ncreated: 2026-12-12\nupdated: 2026-12-12\n---\n\n# Task {i}\n",
                    encoding="utf-8",
                )
            (root / "03 Learning/Knowledge/A.md").write_text(
                "---\ntype: knowledge\nareas: [Machine-Learning]\ncreated: 2026-12-12\nupdated: 2026-12-12\nlearning_status: unassessed\nintent: reference\n---\n\n# A\n",
                encoding="utf-8",
            )
            (root / "03 Learning/Knowledge/B.md").write_text(
                "---\ntype: knowledge\nareas: [Machine Learning]\ncreated: 2026-12-12\nupdated: 2026-12-12\nlearning_status: unassessed\nintent: reference\n---\n\n# B\n",
                encoding="utf-8",
            )
            errors, warnings, _ = verify(root)
            self.assertEqual(errors, [])
            self.assertTrue(any("WIP limit exceeded" in w for w in warnings))
            self.assertTrue(any("Inconsistent area variants" in w for w in warnings))

    def test_demonstrated_requires_evidence_and_application_requires_project(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "03 Learning/Knowledge/Concept.md").write_text(
                "---\ntype: knowledge\nareas: [ML]\ncreated: 2026-12-12\nupdated: 2026-12-12\nlearning_status: demonstrated\nintent: learn\n---\n\n# Concept\n",
                encoding="utf-8",
            )
            (root / "02 Personal/Projects/Child.md").write_text(
                "---\ntype: project\nrole: application\nproject: Ghost\nscope: study\nareas: [ML]\ncreated: 2026-12-12\nupdated: 2026-12-12\nproject_status: active\n---\n\n# Child\n",
                encoding="utf-8",
            )
            errors, _, _ = verify(root)
            self.assertTrue(any("Learning Evidence" in e for e in errors))
            self.assertTrue(any("referenced project does not exist" in e for e in errors))

    def test_domain_folder_scope_and_ideas_consistency(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "01 Professional/Projects/BadWork.md").write_text(
                "---\ntype: project\nscope: personal\nareas: [ML]\ncreated: 2026-12-23\nupdated: 2026-12-23\nproject_status: active\n---\n\n# BadWork\n",
                encoding="utf-8",
            )
            (root / "02 Personal/Tasks/BadTask.md").write_text(
                "---\ntype: task\ndone: false\nstatus: todo\npriority: P2\nscope: work\ncreated: 2026-12-23\nupdated: 2026-12-23\n---\n\n# BadTask\n",
                encoding="utf-8",
            )
            (root / "02 Personal/Ideas/Promoted.md").write_text(
                "---\ntype: project\nscope: personal\nareas: [ML]\ncreated: 2026-12-23\nupdated: 2026-12-23\nproject_status: active\n---\n\n# Promoted\n",
                encoding="utf-8",
            )
            errors, warnings, _ = verify(root)
            self.assertTrue(any("01 Professional/ must have scope: work" in e for e in errors))
            self.assertTrue(any("02 Personal/Tasks/ cannot have scope: work" in e for e in errors))
            self.assertTrue(any("move to 02 Personal/Projects/" in w for w in warnings))

    def test_manual_done_checkbox_sync_and_wip(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            for i in range(3):
                (root / f"01 Professional/Tasks/Active {i}.md").write_text(
                    f"---\ntype: task\ndone: false\nstatus: in_focus\npriority: P1\nscope: work\ncreated: 2026-12-23\nupdated: 2026-12-23\n---\n\n# Active {i}\n",
                    encoding="utf-8",
                )
            (root / "02 Personal/Tasks/ManualDone.md").write_text(
                "---\ntype: task\ndone: true\nstatus: in_focus\npriority: P1\nscope: personal\ncreated: 2026-12-23\nupdated: 2026-12-23\n---\n\n# ManualDone\n",
                encoding="utf-8",
            )
            errors, warnings, _ = verify(root)
            self.assertEqual(errors, [])
            self.assertFalse(any("WIP limit exceeded" in w for w in warnings))
            self.assertTrue(any("manually ticked done: true" in w for w in warnings))

    def test_indexer_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            self.make_vault(root)
            (root / "03 Learning/Knowledge/Concept.md").write_text(
                "---\ntype: knowledge\nareas: [ML]\ncreated: 2026-12-12\nupdated: 2026-12-12\nlearning_status: unassessed\nintent: reference\n---\n\n# Concept\n\nShort summary of the concept.\n",
                encoding="utf-8",
            )
            changed_first, count_first = write_index_if_changed(root)
            changed_second, count_second = write_index_if_changed(root)
            self.assertTrue(changed_first)
            self.assertFalse(changed_second)
            self.assertEqual(count_first, 1)
            self.assertEqual(count_second, 1)

    def test_multiline_list_frontmatter(self) -> None:
        fm, dups = parse_frontmatter(
            "---\ntype: knowledge\nareas:\n  - One\n  - Two\naliases:\n  - Alias A\n---\n"
        )
        self.assertEqual(dups, [])
        assert fm is not None
        self.assertEqual(fm["areas"], ["One", "Two"])
        self.assertEqual(fm["aliases"], ["Alias A"])


if __name__ == "__main__":
    unittest.main()
