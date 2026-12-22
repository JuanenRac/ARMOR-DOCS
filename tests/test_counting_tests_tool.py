# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

import _support  # noqa: F401  (puts tools/ on the path)

import test_count_reader as reader


def write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="")
    return path


class TempCase(unittest.TestCase):
    def setUp(self):
        holder = tempfile.TemporaryDirectory()
        self.addCleanup(holder.cleanup)
        self.root = Path(holder.name)


class StaticCountTests(TempCase):
    """The source scan that stands in for a runner: exact limits of what is counted and what is not."""

    def test_nothing_found_is_none_and_not_zero(self):
        write(self.root / "tests" / "test_a.py", "x = 1\n")
        self.assertIsNone(reader.static_count(self.root, "python"))
        self.assertIsNone(reader.static_count(self.root, "unknown-kind"))

    def test_python_counts_sync_async_and_indented_methods_in_test_files_only(self):
        write(self.root / "tests" / "test_a.py", "def test_a(): pass\nasync def test_b(): pass\n    def test_nested(self): pass\ndef helper_test(): pass\n")
        write(self.root / "tests" / "b_test.py", "def test_c(): pass\n")
        write(self.root / "tests" / "helper.py", "def test_ignored(): pass\n")
        self.assertEqual(reader.static_count(self.root, "python"), 4)

    def test_python_skips_the_folders_of_dependencies_and_builds(self):
        write(self.root / "node_modules" / "x" / "test_a.py", "def test_a(): pass\n")
        write(self.root / "build" / "test_b.py", "def test_b(): pass\n")
        write(self.root / "tests" / "test_c.py", "def test_c(): pass\n")
        self.assertEqual(reader.static_count(self.root, "python"), 1)

    def test_go_counts_tests_and_fuzz_but_not_main_or_methods(self):
        write(self.root / "a_test.go", "func TestA(t *testing.T) {}\nfunc FuzzB(f *testing.F) {}\nfunc TestMain(m *testing.M) {}\nfunc (s *S) TestM(t *testing.T) {}\nfunc Testless() {}\n")
        write(self.root / "a.go", "func TestNotATestFile(t *testing.T) {}\n")
        self.assertEqual(reader.static_count(self.root, "go"), 3)

    def test_cargo_counts_test_attributes_with_and_without_arguments(self):
        write(self.root / "src" / "lib.rs", "#[test]\nfn a() {}\n#[tokio::test]\nasync fn b() {}\n#[tokio::test(flavor = \"multi_thread\")]\nasync fn c() {}\n#[test_case(1)]\nfn d() {}\n")
        self.assertEqual(reader.static_count(self.root, "cargo"), 3)

    def test_js_counts_it_and_test_calls_with_only_and_each(self):
        write(self.root / "src" / "a.test.ts", "it('a', () => {})\n  test('b', () => {})\nit.only('c', () => {})\ntest.each([1])('d', () => {})\nit.skip('e', () => {})\nit ('f', () => {})\nconst it2 = 1\n")
        self.assertEqual(reader.static_count(self.root, "js"), 5)

    def test_js_counts_files_of_a_tests_folder_and_ignores_plain_sources(self):
        write(self.root / "tests" / "helper.js", "test('a', () => {})\n")
        write(self.root / "src" / "main.js", "test('b', () => {})\n")
        self.assertEqual(reader.static_count(self.root, "js"), 1)

    def test_dart_counts_test_and_test_widgets_in_test_files(self):
        write(self.root / "test" / "a_test.dart", "  test('a', () {});\ntestWidgets('b', (t) async {});\ngroup('g', () {});\n")
        write(self.root / "test" / "helper.dart", "test('c', () {});\n")
        self.assertEqual(reader.static_count(self.root, "dart"), 2)

    def test_kotlin_counts_annotations_under_a_test_folder_only(self):
        write(self.root / "app" / "src" / "test" / "A.kt", "@Test\nfun a() {}\n@Test fun b() {}\n@TestOnly fun c() {}\n")
        write(self.root / "app" / "src" / "main" / "B.kt", "@Test\nfun d() {}\n")
        self.assertEqual(reader.static_count(self.root, "kotlin"), 2)

    def test_swift_counts_test_functions_of_a_tests_folder(self):
        write(self.root / "Tests" / "AppTests.swift", "func testA() {}\n    func testB() throws {}\nfunc helper() {}\n")
        self.assertEqual(reader.static_count(self.root, "swift"), 2)

    def test_ctest_counts_each_name_once(self):
        write(self.root / "tests" / "CMakeLists.txt", "add_test(NAME one COMMAND x)\nadd_test(NAME one COMMAND y)\n  add_test( NAME two COMMAND z)\n# add_test(NAME three COMMAND z)\n")
        self.assertEqual(reader.static_count(self.root, "ctest"), 2)

    def test_chost_counts_the_assert_call_sites(self):
        write(self.root / "tests" / "test_x.c", "TEST_ASSERT(a);\nTEST_ASSERT(b); TEST_ASSERT(c);\nTEST_ASSERT_EQUAL(1, 1);\n")
        write(self.root / "tests" / "helper.c", "TEST_ASSERT(z);\n")
        self.assertEqual(reader.static_count(self.root, "chost"), 3)

    def test_chost_without_a_tests_folder_is_none(self):
        self.assertIsNone(reader.static_count(self.root, "chost"))


class DocumentPatternTests(unittest.TestCase):
    """What the badge and the Tests row of a README are read as."""

    def test_badge_in_every_language_word_and_the_encoded_forms(self):
        for word in ("Tests", "Test", "Pruebas", "Testes", "テスト", "%E3%83%86%E3%82%B9%E3%83%88", "测试", "%E6%B5%8B%E8%AF%95"):
            with self.subTest(word=word):
                self.assertEqual(reader.BADGE.findall(f"![x](https://img.shields.io/badge/{word}-123-green)"), ["123"])

    def test_badge_without_a_number_or_for_other_labels_is_not_read(self):
        self.assertEqual(reader.BADGE.findall("https://img.shields.io/badge/Tests-passing-green"), [])
        self.assertEqual(reader.BADGE.findall("https://img.shields.io/badge/Coverage-90-green"), [])

    def test_row_reads_the_first_cell_number_only_at_line_start(self):
        self.assertEqual(reader.ROW.findall("| Tests | 12 | ok |\n"), ["12"])
        self.assertEqual(reader.ROW.findall("text | Tests | 12 |\n"), [])
        self.assertEqual(reader.ROW.findall("|Tests|12|\n|  Pruebas  |   7 |\n"), ["12", "7"])

    def test_row_needs_a_word_boundary_after_the_number(self):
        self.assertEqual(reader.ROW.findall("| Tests | 12abc |\n"), [])
        self.assertEqual(reader.ROW.findall("| Tests | 1,234 |\n"), ["1"])   # a thousands separator cuts the number: a lax read
        self.assertEqual(reader.ROW.findall("| Tests | 12.5 |\n"), ["12"])

    def test_row_accepts_unicode_digits_that_int_reads_as_the_same_number(self):
        found = reader.ROW.findall("| Tests | \u0663\u0664 |\n")   # Arabic-Indic digits
        self.assertEqual(found, ["\u0663\u0664"])
        self.assertEqual(int(found[0]), 34)

    def test_row_with_a_final_line_without_newline_still_matches(self):
        self.assertEqual(reader.ROW.findall("| Tests | 9"), ["9"])


class ManifestCountTests(TempCase):
    def counts(self, data):
        write(self.root / "x.project.json", json.dumps(data))
        return reader.manifest_counts(self.root)

    def test_keys_ending_in_tests_or_count_forms_are_read(self):
        found = self.counts({"tests": 5, "test_count": 6, "testscount": 7, "unit_tests": 8, "tests_total": 9, "testing": 10})
        self.assertEqual(sorted(n for _, n in found), [5, 6, 7, 8])

    def test_a_dict_value_uses_its_count(self):
        self.assertEqual(self.counts({"tests": {"count": 4, "method": "exact"}}), [("x.project.json:tests", 4)])

    def test_bool_float_string_and_missing_counts_are_ignored(self):
        self.assertEqual(self.counts({"tests": True, "unit_tests": 3.0, "test_count": "4", "a_tests": {"command": "x"}, "b_tests": None}), [])

    def test_zero_is_a_number_and_negative_too(self):
        found = self.counts({"tests": 0, "unit_tests": -1})
        self.assertEqual(sorted(n for _, n in found), [-1, 0])

    def test_a_broken_manifest_is_skipped(self):
        write(self.root / "bad.project.json", "{not json")
        write(self.root / "ok.project.json", json.dumps({"tests": 2}))
        self.assertEqual(reader.manifest_counts(self.root), [("ok.project.json:tests", 2)])

    def test_only_project_json_files_are_read(self):
        write(self.root / "other.json", json.dumps({"tests": 2}))
        self.assertEqual(reader.manifest_counts(self.root), [])


class SpecFromGlanceTests(TempCase):
    def spec(self, commands):
        glance = write(self.root / "glance.json", json.dumps({"repos": {name: {"tests": {"command": cmd}} for name, cmd in commands.items()}}))
        return reader.spec_from_glance(str(glance))

    def test_the_command_chooses_the_kind_of_suite(self):
        spec = self.spec({"A": "cargo test", "B": "go test ./...", "C": "npm test", "D": "flutter test", "E": "./gradlew test", "F": "python -m unittest"})
        self.assertEqual({k: v["kinds"] for k, v in spec.items()}, {"A": ["cargo"], "B": ["go"], "C": ["js"], "D": ["dart"], "E": ["kotlin"], "F": ["python"]})

    def test_a_python_command_names_its_folder(self):
        spec = self.spec({"A": "python -m pytest agent/tests -q", "B": "python -m unittest discover -s src/t", "C": "python -m pytest"})
        self.assertEqual(spec["A"]["pytest_dir"], "agent/tests")
        self.assertEqual(spec["B"]["pytest_dir"], "src/t")
        self.assertNotIn("pytest_dir", spec["C"])

    def test_an_empty_or_missing_command_adds_no_entry(self):
        glance = write(self.root / "g.json", json.dumps({"repos": {"A": {"tests": {"command": ""}}, "B": {}, "C": {"tests": None}}}))
        self.assertEqual(reader.spec_from_glance(str(glance)), {})

    def test_cargo_wins_over_the_other_words_of_the_same_command(self):
        self.assertEqual(self.spec({"A": "cargo test && npm test"})["A"]["kinds"], ["cargo"])


class ReportFileTests(TempCase):
    def test_a_report_must_be_schema_one_with_repos(self):
        for body in ({"schema": 2, "repos": {}}, {"schema": 1}, {"repos": {}}):
            with self.subTest(body=body):
                with self.assertRaises(SystemExit):
                    reader.load_report(str(write(self.root / "r.json", json.dumps(body))))
        self.assertEqual(reader.load_report(str(write(self.root / "ok.json", json.dumps({"schema": 1, "repos": {}})))), {"schema": 1, "repos": {}})

    def test_from_glance_keeps_integer_counts_only_and_marks_the_method(self):
        glance = write(self.root / "g.json", json.dumps({"repos": {
            "A": {"tests": {"count": 5, "method": "exact"}},
            "B": {"tests": {"count": 6, "method": "scan"}},
            "C": {"tests": {"count": "7"}},
            "D": {"tests": {"count": 8.0}},
            "E": {},
        }}))
        out = self.root / "out.json"
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            code = reader.main(["from-glance", str(glance), "--out", str(out)])
        self.assertEqual(code, 0)
        repos = json.loads(out.read_text(encoding="utf-8"))["repos"]
        self.assertEqual({k: (v["count"], v["method"]) for k, v in repos.items()}, {"A": (5, "exact"), "B": (6, "approx")})
        self.assertIn("TEST_COUNT_FROM_GLANCE=DONE repos=2 exact=1", printed.getvalue())

    def test_the_written_report_has_sorted_keys_and_a_final_line_break(self):
        glance = write(self.root / "g.json", json.dumps({"repos": {"B": {"tests": {"count": 1}}, "A": {"tests": {"count": 2}}}}))
        out = self.root / "out.json"
        with contextlib.redirect_stdout(io.StringIO()):
            reader.main(["from-glance", str(glance), "--out", str(out)])
        text = out.read_text(encoding="utf-8")
        self.assertTrue(text.endswith("}\n"))
        self.assertLess(text.index('"A"'), text.index('"B"'))


class ApplyGlanceTests(TempCase):
    def apply(self, glance_text, report_repos):
        glance = write(self.root / "glance.json", glance_text)
        report = write(self.root / "report.json", json.dumps({"schema": 1, "repos": report_repos}))
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            reader.main(["apply-glance", str(report), str(glance)])
        return glance.read_bytes().decode("utf-8"), printed.getvalue()

    def glance(self, newline="\n", **counts):
        data = {"repos": {name: {"tests": {"count": n, "method": "scan"}} for name, n in counts.items()}}
        return json.dumps(data, indent=2).replace("\n", newline) + newline

    def test_only_exact_rows_with_a_count_change_the_file(self):
        text, out = self.apply(self.glance(A=1, B=2, C=3, D=4), {
            "A": {"count": 10, "method": "exact"},
            "B": {"count": 20, "method": "approx"},
            "C": {"count": 0, "method": "exact"},
            "D": {"count": 40, "method": "exact", "partial": ["go"]},
        })
        repos = json.loads(text)["repos"]
        self.assertEqual({k: v["tests"]["count"] for k, v in repos.items()}, {"A": 10, "B": 2, "C": 3, "D": 4})
        self.assertEqual(repos["A"]["tests"]["method"], "exact")
        self.assertEqual(repos["B"]["tests"]["method"], "scan")
        self.assertIn("A 1 -> 10", out)
        self.assertIn("TEST_COUNT_APPLY=DONE changed=1", out)

    def test_an_unchanged_count_leaves_the_bytes_alone(self):
        original = self.glance(A=5)
        text, out = self.apply(original, {"A": {"count": 5, "method": "exact"}})
        self.assertEqual(text, original)
        self.assertIn("no count changed", out)
        self.assertIn("changed=0", out)

    def test_the_line_ending_of_the_file_is_kept(self):
        text, _ = self.apply(self.glance("\r\n", A=1), {"A": {"count": 2, "method": "exact"}})
        self.assertIn("\r\n", text)
        self.assertNotIn("\n", text.replace("\r\n", ""))
        self.assertTrue(text.endswith("\r\n"))
        text, _ = self.apply(self.glance("\n", A=1), {"A": {"count": 2, "method": "exact"}})
        self.assertNotIn("\r", text)

    def test_a_repo_that_is_not_in_the_report_or_has_no_tests_block_is_skipped(self):
        text, _ = self.apply(json.dumps({"repos": {"A": {}, "B": {"tests": "x"}, "C": {"tests": {"count": 1}}}}), {"A": {"count": 9, "method": "exact"}, "B": {"count": 9, "method": "exact"}})
        self.assertEqual(json.loads(text)["repos"]["C"]["tests"]["count"], 1)
        self.assertEqual(json.loads(text)["repos"]["B"]["tests"], "x")


class CheckTests(TempCase):
    def make_repo(self, name, readme, manifest=None):
        write(self.root / name / "README.md", readme)
        if manifest is not None:
            write(self.root / name / "x.project.json", json.dumps(manifest))

    def check(self, repos, *extra):
        report = write(self.root / "r.json", json.dumps({"schema": 1, "repos": repos}))
        with contextlib.redirect_stdout(io.StringIO()) as printed:
            code = reader.main(["check", str(report), "--workspace", str(self.root), *extra])
        return code, printed.getvalue()

    def test_matching_documents_pass(self):
        self.make_repo("R", "![t](https://img.shields.io/badge/Tests-7-green)\n| Tests | 7 |\n", {"tests": 7})
        code, out = self.check({"R": {"count": 7, "method": "exact"}})
        self.assertEqual(code, 0)
        self.assertIn("OK   R", out)
        self.assertIn("documents=3", out)
        self.assertIn("TEST_COUNT_CHECK=PASS repos=1 failing=0", out)

    def test_a_difference_of_an_exact_row_fails_and_names_where(self):
        self.make_repo("R", "| Tests | 6 |\n", {"tests": 7})
        code, out = self.check({"R": {"count": 7, "method": "exact"}})
        self.assertEqual(code, 1)
        self.assertIn("FAIL R", out)
        self.assertIn("README.md row=6", out)
        self.assertIn("TEST_COUNT_CHECK=FAIL repos=1 failing=1", out)

    def test_a_difference_of_an_approximate_row_only_warns(self):
        self.make_repo("R", "| Tests | 6 |\n")
        code, out = self.check({"R": {"count": 7, "method": "approx"}})
        self.assertEqual(code, 0)
        self.assertIn("warn R", out)

    def test_partial_unmeasured_and_missing_repos_are_not_compared(self):
        self.make_repo("P", "| Tests | 1 |\n")
        self.make_repo("U", "| Tests | 1 |\n")
        code, out = self.check({"P": {"count": 9, "method": "exact", "partial": ["go"]}, "U": {"count": None, "method": "unmeasured"}, "Gone": {"count": 3, "method": "exact"}})
        self.assertEqual(code, 0)
        self.assertIn("repos=0 failing=0", out)

    def test_repo_filter_limits_the_check(self):
        self.make_repo("A", "| Tests | 1 |\n")
        self.make_repo("B", "| Tests | 1 |\n")
        code, out = self.check({"A": {"count": 5, "method": "exact"}, "B": {"count": 1, "method": "exact"}}, "--repo", "B")
        self.assertEqual(code, 0)
        self.assertIn("repos=1", out)

    def test_a_repo_with_no_documents_passes_with_zero_documents(self):
        write(self.root / "R" / "README.md", "no numbers here\n")
        code, out = self.check({"R": {"count": 4, "method": "exact"}})
        self.assertEqual(code, 0)
        self.assertIn("documents=0", out)

    def test_the_translated_readmes_are_read_too(self):
        write(self.root / "R" / "README.md", "| Tests | 4 |\n")
        write(self.root / "R" / "README_por.md", "| Testes | 3 |\n")
        code, out = self.check({"R": {"count": 4, "method": "exact"}})
        self.assertEqual(code, 1)
        self.assertIn("README_por.md row=3", out)


class MeasureRepoTests(TempCase):
    def test_a_repo_without_suites_is_unmeasured(self):
        self.assertEqual(reader.measure_repo(self.root, {}, False), {"count": None, "method": "unmeasured", "kinds": {}})

    def test_a_chost_suite_is_exact_and_the_static_figure_follows(self):
        write(self.root / "tests" / "test_x.c", "TEST_ASSERT(a);\nTEST_ASSERT(b);\n")
        row = reader.measure_repo(self.root, {}, False)
        self.assertEqual((row["count"], row["method"], row["kinds"], row["exact_kinds"], row["static"]), (2, "exact", {"chost": 2}, ["chost"], {"chost": 2}))
        self.assertNotIn("partial", row)

    def test_the_only_filter_reports_the_suites_left_out_as_partial(self):
        write(self.root / "tests" / "test_x.c", "TEST_ASSERT(a);\n")
        write(self.root / "Cargo.toml", "[package]\n")
        write(self.root / "src" / "lib.rs", "#[test]\nfn a() {}\n")
        row = reader.measure_repo(self.root, {}, False, {"chost"})
        self.assertEqual(row["kinds"], {"chost": 1})
        self.assertEqual(row["partial"], ["cargo"])

    def test_a_compiling_suite_outside_actions_is_approximate(self):
        write(self.root / "Cargo.toml", "[package]\n")
        write(self.root / "src" / "lib.rs", "#[test]\nfn a() {}\n#[test]\nfn b() {}\n")
        row = reader.measure_repo(self.root, {}, False)
        self.assertEqual((row["count"], row["method"], row["exact_kinds"]), (2, "approx", []))

    def test_a_spec_with_kinds_replaces_the_detected_ones(self):
        write(self.root / "tests" / "test_x.c", "TEST_ASSERT(a);\n")
        write(self.root / "Cargo.toml", "[package]\n")
        write(self.root / "src" / "lib.rs", "#[test]\nfn a() {}\n")
        row = reader.measure_repo(self.root, {"kinds": ["cargo"]}, False)
        self.assertEqual(row["kinds"], {"cargo": 1})


class PythonTargetsTests(TempCase):
    def test_nested_test_folders_collapse_into_the_top_one(self):
        write(self.root / "tests" / "test_a.py", "")
        write(self.root / "tests" / "sub" / "test_b.py", "")
        write(self.root / "agent" / "tests" / "test_c.py", "")
        self.assertEqual(reader.python_targets(self.root, {}), ["agent/tests", "tests"])

    def test_a_spec_folder_that_does_not_exist_gives_no_target(self):
        self.assertEqual(reader.python_targets(self.root, {"pytest_dir": "nope"}), [])
        write(self.root / "t" / "x.py", "")
        self.assertEqual(reader.python_targets(self.root, {"pytest_dir": "t"}), ["t"])

    def test_a_test_file_at_the_root_is_the_dot_folder(self):
        write(self.root / "test_a.py", "")
        self.assertEqual(reader.python_targets(self.root, {}), ["."])


if __name__ == "__main__":
    unittest.main()
