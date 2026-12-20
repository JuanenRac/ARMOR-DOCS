# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import _support  # noqa: F401  (puts tools/ on the path)

import doc_facts


class MeasuredCountTests(unittest.TestCase):
    """The figures that count tests follow the number measured in GitHub Actions, moved by what changed since."""

    def setUp(self):
        self.holder = tempfile.TemporaryDirectory()
        self.root = Path(self.holder.name)
        self.addCleanup(self.holder.cleanup)
        repo = self.root / "ARMOR-X"
        (repo / "tests").mkdir(parents=True)
        (repo / "armor.project.json").write_text(json.dumps({"version": "0.0.1"}), encoding="utf-8")
        self.tests_file = repo / "tests" / "test_a.py"
        self.tests_file.write_text("def test_a(): pass\ndef test_b(): pass\n", encoding="utf-8")
        self.measured = self.root / "test_counts.json"
        for patcher in (mock.patch.object(doc_facts, "FAMILY", self.root), mock.patch.object(doc_facts, "MEASURED_FILE", self.measured), mock.patch.dict("os.environ", {"ARMOR_FACTS_SOURCE": "worktree"})):
            patcher.start()
            self.addCleanup(patcher.stop)

    def write_measure(self, python: int, scan: int, exact: bool = True) -> None:
        row = {"kinds": {"python": python}, "exact_kinds": ["python"] if exact else [], "fact_scan": {"tests": scan, "unittest": scan}}
        self.measured.write_text(json.dumps({"schema": 1, "repos": {"ARMOR-X": row}}), encoding="utf-8")

    def test_without_a_measure_the_scan_is_the_figure(self):
        self.assertEqual(doc_facts.value("tests:ARMOR-X"), "2")

    def test_an_exact_measure_replaces_the_scan_and_follows_later_changes(self):
        self.write_measure(python=5, scan=2)   # parametrised tests: the runner collects 5 where the scan sees 2
        self.assertEqual(doc_facts.value("tests:ARMOR-X"), "5")
        self.tests_file.write_text("def test_a(): pass\ndef test_b(): pass\ndef test_c(): pass\n", encoding="utf-8")
        self.assertEqual(doc_facts.value("tests:ARMOR-X"), "6")

    def test_an_approximate_measure_is_ignored(self):
        self.write_measure(python=99, scan=2, exact=False)
        self.assertEqual(doc_facts.value("tests:ARMOR-X"), "2")

    def test_the_structure_figures_are_checked_against_the_measured_number(self):
        self.write_measure(python=5, scan=2)
        docs = self.root / "ARMOR-X" / "docs"
        docs.mkdir()
        (docs / "structure.json").write_text(json.dumps({"tree": [{"name": "tests/", "desc": {"en": "5 tests of the package"}}]}), encoding="utf-8")
        self.assertEqual(doc_facts.structure_problems(["ARMOR-X"]), [])
        (docs / "structure.json").write_text(json.dumps({"tree": [{"name": "tests/", "desc": {"en": "2 tests of the package"}}]}), encoding="utf-8")
        self.assertEqual(len(doc_facts.structure_problems(["ARMOR-X"])), 1)

    def test_import_measured_writes_the_file_from_a_report(self):
        report = self.root / "report.json"
        report.write_text(json.dumps({"schema": 1, "measured_in": "actions", "repos": {"ARMOR-X": {"count": 5, "method": "exact", "kinds": {"python": 5}, "exact_kinds": ["python"]}, "ARMOR-Y": {"count": 1, "method": "approx", "kinds": {"python": 1}, "exact_kinds": []}}}), encoding="utf-8")
        self.assertEqual(doc_facts.import_measured(str(report)), 0)
        data = json.loads(self.measured.read_text(encoding="utf-8"))
        self.assertEqual(list(data["repos"]), ["ARMOR-X"])
        self.assertEqual(data["repos"]["ARMOR-X"]["fact_scan"]["tests"], 2)
        self.assertEqual(doc_facts.value("tests:ARMOR-X"), "5")


if __name__ == "__main__":
    unittest.main()
