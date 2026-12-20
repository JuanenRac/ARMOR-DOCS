# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
import contextlib
import io
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import _support  # noqa: F401  (puts tools/ on the path)

import make_readmes
from make_readmes import LANGUAGES, ORDER, UI, RELATED

CODES = [code for code, *_ in LANGUAGES]
REAL_ROOT = Path(__file__).resolve().parents[2]

_REAL_FACT = make_readmes.fact
_FACT_PATCH = None


def _fact_or_placeholder(name):
    """The figures of ARMOR-COMMON are read for real (its CI step puts it next to this repository); a figure whose repository is not there, such as a test count of a node, is a placeholder here: they are tested in test_doc_facts."""
    try:
        return _REAL_FACT(name)
    except make_readmes.doc_facts.Unavailable:
        return "1"


def setUpModule():
    global _FACT_PATCH
    _FACT_PATCH = mock.patch.object(make_readmes, "fact", _fact_or_placeholder)
    _FACT_PATCH.start()


def tearDownModule():
    _FACT_PATCH.stop()


def structure_spec(name, tests="the tests"):
    """The smallest docs/structure.json that draws a tree: the file the READMEs of a repository take their file tree from."""
    return {"repo": name, "cards": [{"name": "src/", "tree": "the code"}, {"name": "tests/", "tree": tests}]}


def fake_root(version="1.2.3", maturity="functional"):
    holder = tempfile.TemporaryDirectory()
    root = Path(holder.name)
    for name in ORDER:
        (root / name).mkdir()
        (root / name / "armor.project.json").write_text(json.dumps({"name": name, "version": version, "maturity": maturity, "stack": "Python / Test"}), encoding="utf-8")
        (root / name / "docs").mkdir()
        (root / name / "docs" / "structure.json").write_text(json.dumps(structure_spec(name)), encoding="utf-8")
    return holder, root


def headings(text):
    return re.findall(r"(?m)^## ", text)


class SourceConsistencyTests(unittest.TestCase):
    def test_the_eight_languages_of_the_family(self):
        self.assertEqual(CODES, ["en", "es", "fr", "it", "de", "zh", "ja", "pt"])
        self.assertEqual([file for _c, file, *_ in LANGUAGES], ["README.md", "README_spa.md", "README_fra.md", "README_ita.md", "README_deu.md", "README_zho.md", "README_jpn.md", "README_por.md"])

    def test_every_language_has_the_same_interface_words(self):
        expected = set(UI["en"])
        for code in CODES:
            self.assertEqual(set(UI[code]), expected, code)
            for key, value in UI[code].items():
                if isinstance(value, (dict, list)):   # the words of the universal layout that come in a group (alt texts, the one-line descriptions of the family)
                    self.assertTrue(value and all(str(item).strip() for item in (value.values() if isinstance(value, dict) else value)), f"{code}.{key} is empty")
                else:
                    self.assertTrue(value.strip(), f"{code}.{key} is empty")

    def test_every_language_describes_every_repository_once(self):
        for code in CODES:
            self.assertEqual(set(RELATED[code]), set(ORDER), code)
            for name, text in RELATED[code].items():
                self.assertTrue(text.strip(), f"{code}.{name}")
        self.assertEqual(len(ORDER), len(set(ORDER)))

    def test_every_manifest_of_screenshots_is_complete(self):
        from readme_src import shots
        for name in ORDER:
            repo = REAL_ROOT / name
            if shots.has(repo):
                self.assertEqual(shots.problems(repo), [], name)

    def test_every_repository_has_its_text_in_every_language(self):
        for name in ORDER:
            data = make_readmes.load(name)
            self.assertEqual(set(data.TEXT), set(CODES), name)
            universal = data.FACTS.get("layout") == "universal"
            for code in CODES:
                text = data.TEXT[code]
                for key in (("tagline", "honest", "glance", "body") if universal else ("tagline", "honest", "bullets")):
                    self.assertTrue(text.get(key), f"{name}.{code}.{key}")
                if not universal:
                    self.assertTrue(all(isinstance(item, str) and item.strip() for item in text["bullets"]), f"{name}.{code}")
            for key in (("emoji", "badges", "license_badge") if universal else ("emoji", "badges", "structure", "build")):
                self.assertIn(key, data.FACTS, name)

    def test_the_languages_of_a_repository_have_the_same_shape(self):
        for name in ORDER:
            data = make_readmes.load(name)
            reference = data.TEXT["en"]
            if data.FACTS.get("layout") == "universal":
                for code in CODES:
                    text = data.TEXT[code]
                    self.assertEqual(list(text["body"]), list(reference["body"]), f"{name}.{code} sections")
                    self.assertEqual(len(text["glance"]), len(reference["glance"]), f"{name}.{code} glance")
                    self.assertEqual(len(text.get("docs", [])), len(reference.get("docs", [])), f"{name}.{code} docs")
                    for section, body in text["body"].items():
                        self.assertEqual(body.count("\n### "), reference["body"][section].count("\n### "), f"{name}.{code} {section} sub-sections")
                        self.assertEqual(body.count("\n|"), reference["body"][section].count("\n|"), f"{name}.{code} {section} table rows")
                continue
            for code in CODES:
                text = data.TEXT[code]
                self.assertEqual(len(text["bullets"]), len(reference["bullets"]), f"{name}.{code} bullets")
                self.assertEqual(len(text.get("sections", [])), len(reference.get("sections", [])), f"{name}.{code} sections")
                for mine, theirs in zip(text.get("sections", []), reference.get("sections", []), strict=True):
                    self.assertEqual(len(mine["bullets"]), len(theirs["bullets"]), f"{name}.{code} {mine['title']}")
                self.assertEqual(bool(text.get("fit")), bool(reference.get("fit")), f"{name}.{code} fit")
                self.assertEqual(bool(text.get("hardware")), bool(reference.get("hardware")), f"{name}.{code} hardware")


class UniversalLayoutTests(unittest.TestCase):
    """A repository written in the universal layout (the sample is ARMOR-VOICE-AI): the 22 sections in their order, in the eight languages."""

    def setUp(self):
        holder, self.root = fake_root(version="0.3.1", maturity="established")
        self.addCleanup(holder.cleanup)

    def test_the_universal_readme_has_the_sections_in_order_and_passes_the_universal_check(self):
        import universal_readme_check as check
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(make_readmes, "ROOT", self.root):
            for code, file, *_ in LANGUAGES:
                (Path(folder) / file).write_text(make_readmes.render("ARMOR-VOICE-AI", code), encoding="utf-8")
            self.assertEqual(check.check_repository(Path(folder)), [])

    def test_the_version_and_the_maturity_come_from_the_manifest(self):
        with mock.patch.object(make_readmes, "ROOT", self.root):
            text = make_readmes.render("ARMOR-VOICE-AI", "en")
        self.assertIn("badge/Version-0.3.1-", text)
        self.assertIn("| Version | `0.3.1` |", text)
        self.assertIn("| Maturity | Established |", text)

    def test_the_sections_follow_the_fixed_order_and_the_icons_do_not_change_with_the_language(self):
        with mock.patch.object(make_readmes, "ROOT", self.root):
            sequences = {code: re.findall(r"(?m)^## (\S+)", make_readmes.render("ARMOR-VOICE-AI", code)) for code in CODES}
        self.assertEqual(len({tuple(value) for value in sequences.values()}), 1)
        order = [icon for _section, icon in make_readmes.SECTIONS]
        positions = [order.index(icon) for icon in sequences["en"]]
        self.assertEqual(positions, sorted(positions))
        self.assertEqual(sequences["en"][:2], ["📋", "🚦"])
        self.assertEqual(sequences["en"][-2:], ["👤", "📜"])


class StatusTableTests(unittest.TestCase):
    def test_every_repository_of_the_registry_has_a_status_table(self):
        import registry
        names = [entry["name"] for entry in json.loads(registry.REGISTRY_FILE.read_text(encoding="utf-8"))["repositories"]]
        self.assertEqual(sorted(names), sorted(ORDER))
        holder, root = fake_root()
        self.addCleanup(holder.cleanup)
        with mock.patch.object(make_readmes, "ROOT", root):   # the manifests of the other repositories are not needed: only the table is looked at
            for name in names:
                rows = make_readmes.load(name).FACTS.get("status")
                self.assertTrue(rows, f"{name} has no status table")
                for code in CODES:
                    self.assertIn("## 🚦 " + UI[code]["status"], make_readmes.render(name, code), f"{name} {code}")

    def test_the_current_tables_have_no_problem(self):
        self.assertEqual(make_readmes.status_problems(), [])

    def test_a_missing_table_a_missing_note_or_a_wrong_light_is_reported(self):
        data = make_readmes.load("ARMOR-NODE-SOLAR")
        original_facts, original_text = data.FACTS["status"], data.TEXT["de"]["status"]
        self.addCleanup(lambda: (data.FACTS.__setitem__("status", original_facts), data.TEXT["de"].__setitem__("status", original_text)))
        del data.FACTS["status"]
        self.assertTrue(any("no status table" in problem for problem in make_readmes.status_problems(["ARMOR-NODE-SOLAR"])))
        data.FACTS["status"] = [["software", "blue"]] + [list(row) for row in original_facts[1:]]
        self.assertTrue(any("unknown light" in problem for problem in make_readmes.status_problems(["ARMOR-NODE-SOLAR"])))
        data.FACTS["status"] = original_facts
        data.TEXT["de"]["status"] = {key: value for key, value in original_text.items() if key != "docs"}
        self.assertTrue(any("no de note" in problem for problem in make_readmes.status_problems(["ARMOR-NODE-SOLAR"])))

    def test_check_fails_when_a_repository_has_no_table(self):
        with mock.patch.object(make_readmes, "status_problems", return_value=["ARMOR-X: no status table (FACTS['status'])"]),                 mock.patch("sys.argv", ["make_readmes.py", "--check"]), contextlib.redirect_stderr(io.StringIO()) as errors:
            self.assertEqual(make_readmes.main(), 1)
        self.assertIn("no status table", errors.getvalue())


class RenderTests(unittest.TestCase):
    def setUp(self):
        self.holder, self.root = fake_root()
        self.addCleanup(self.holder.cleanup)
        patcher = mock.patch.object(make_readmes, "ROOT", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_the_version_and_the_maturity_come_from_the_manifest(self):
        for name in ("ARMOR-NODE-RADAR", "ARMOR-DOCS"):
            text = make_readmes.render(name, "en")
            self.assertIn("Version-1.2.3-0f6cbd.svg", text)
            self.assertIn("Maturity-functional-00E5FF.svg", text)
        (self.root / "ARMOR-NODE-RADAR" / "armor.project.json").write_text(json.dumps({"version": "0.8.4.1", "maturity": "production", "stack": "C++"}), encoding="utf-8")
        text = make_readmes.render("ARMOR-NODE-RADAR", "en")
        self.assertIn("Version-0.8.4.1-0f6cbd.svg", text)
        self.assertIn("Maturity-production-1F883D.svg", text)
        self.assertNotIn("Version-1.2.3", text)

    def test_a_version_written_in_the_facts_is_replaced_not_duplicated(self):
        text = make_readmes.render("ARMOR-NODE-RADAR", "en")
        self.assertEqual(text.count("badge/Version-"), 1)
        self.assertEqual(text.count("badge/Maturity-"), 1)

    def test_every_repository_renders_in_every_language(self):
        for name in ORDER:
            for code in CODES:
                text = make_readmes.render(name, code)
                self.assertIn("# ", text)
                self.assertIn(name, text)
                self.assertTrue(text.endswith("\n"), (name, code))

    def test_all_languages_of_a_repository_have_the_same_section_structure(self):
        for name in ORDER:
            counts = {code: len(headings(make_readmes.render(name, code))) for code in CODES}
            self.assertEqual(len(set(counts.values())), 1, (name, counts))

    def test_the_language_bar_marks_the_current_language_and_links_the_rest(self):
        text = make_readmes.render("ARMOR-NODE-RADAR", "fr")
        self.assertIn("<b>Français</b>", text)
        self.assertIn('<a href="README.md">', text)
        self.assertIn('<a href="README_por.md">', text)
        self.assertNotIn('<a href="README_fra.md">', text)

    def test_the_list_of_the_family_marks_this_repository_and_links_the_others(self):
        text = make_readmes.render("ARMOR-VISION", "en")
        self.assertIn("**ARMOR-VISION** (this repository)", text)
        self.assertIn("**[ARMOR-SERVER](https://github.com/JuanenRac/ARMOR-SERVER)**", text)
        for name in ORDER:
            self.assertIn(name, text)

    def test_no_image_appears_twice_in_a_readme_and_the_whole_family_is_listed_once(self):
        for name in ORDER:
            for code in CODES:
                text = make_readmes.render(name, code)
                images = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text)
                self.assertEqual(len(images), len(set(images)), (name, code, "an image is drawn twice"))
                listed = re.findall(r"(?m)^\* \*\*(?:\[)?(ARMOR-[A-Z-]+)", text)
                self.assertEqual(sorted(listed), sorted(ORDER), (name, code, "the family is not listed once each"))

    def test_the_documentation_repository_links_its_own_files_the_others_link_to_github(self):
        own = make_readmes.render("ARMOR-DOCS", "en")
        other = make_readmes.render("ARMOR-VISION", "en")
        self.assertIn("(docs/CAPABILITY_MATRIX.md)", own)
        self.assertIn("(https://github.com/JuanenRac/ARMOR-DOCS/blob/main/docs/CAPABILITY_MATRIX.md)", other)

    def test_the_banner_is_a_local_file_of_the_repository(self):
        self.assertIn('<img src="images/ARMOR_BANNER.svg"', make_readmes.render("ARMOR-NODE-HMI", "en"))

    def test_the_owner_is_the_only_personal_address(self):
        for code in CODES:
            text = make_readmes.render("ARMOR-COMMON", code)
            addresses = set(re.findall(r"[\w.+-]+@[\w-]+\.[a-z.]+", text))
            self.assertEqual(addresses, {"electrohobby3d@gmail.com"}, code)

    def test_the_glance_table_only_appears_when_the_repository_states_its_hardware(self):
        for name in ORDER:
            data = make_readmes.load(name)
            with_table = "## 📋" in make_readmes.render(name, "en")
            self.assertEqual(with_table, "hardware" in data.TEXT["en"] or data.FACTS.get("layout") == "universal", name)

    def test_screenshots_are_a_picture_and_a_caption_each(self):
        from readme_src import shots
        names = [name for name in ORDER if shots.has(REAL_ROOT / name)]
        if not names:
            self.skipTest("no sibling repository with screenshots next to this one")
        for name in names:
            with mock.patch.object(make_readmes, "ROOT", REAL_ROOT):
                text = make_readmes.render(name, "en")
            self.assertIn("## 🖼️ Screenshots", text)
            screens = shots.read(REAL_ROOT / name)
            self.assertEqual(text.count('<img src="images/screenshots/'), len(screens))
            for screen in screens:
                self.assertIn(f"images/screenshots/{screen['file']}", text)

    def test_outputs_are_eight_files_per_repository_in_its_folder(self):
        files = make_readmes.outputs()
        self.assertEqual(len(files), len(ORDER) * 8)
        self.assertIn(self.root / "ARMOR-NODE-RADAR" / "README_zho.md", files)


class FileTreeTests(unittest.TestCase):
    """The file tree of every README is drawn from docs/structure.json of its repository and never typed in a source."""

    def test_no_source_types_the_file_tree(self):
        self.assertEqual(make_readmes.literal_tree_problems(), [])

    def test_a_tree_typed_in_a_source_is_found(self):
        typed = "<details>\n\n```text\nARMOR-X/\n\u251c\u2500\u2500 src/   the code\n\u2514\u2500\u2500 tests/   the tests\n```\n\n</details>"
        data = mock.Mock(TEXT={code: {"body": {"structure": typed}} for code in CODES}, FACTS={})
        with mock.patch.object(make_readmes, "load", return_value=data):
            problems = make_readmes.literal_tree_problems(["ARMOR-COMMON"])
        self.assertEqual(len(problems), len(CODES))
        self.assertIn("types the file tree by hand", problems[0])

    def test_every_source_asks_for_the_tree_with_a_marker(self):
        for name in ORDER:
            data = make_readmes.load(name)
            for code in CODES:
                body = data.TEXT[code].get("body", {}).get("structure") or data.TEXT[code].get("structure_own") or ""
                self.assertIn("{{tree:" + code + ":" + name + "}}", body, f"{name} {code}")

    def test_the_picture_text_is_in_the_language_of_the_readme(self):
        from readme_src import _kit
        alts = {_kit.structure(code, "ARMOR-X").split('alt="')[1].split('"')[0] for code in CODES}
        self.assertEqual(len(alts), len(CODES))
        self.assertTrue(all("ARMOR-X" in alt for alt in alts))

    def test_the_marker_is_replaced_by_the_tree_of_the_repository(self):
        holder, root = fake_root()
        self.addCleanup(holder.cleanup)
        with mock.patch.object(make_readmes, "ROOT", root):
            for code in CODES:
                text = make_readmes.render("ARMOR-NODE-HMI", code)
                self.assertNotIn("{{tree:", text)
                self.assertIn("\u251c\u2500\u2500 src/     the code\n\u2514\u2500\u2500 tests/   the tests", text, code)

    def test_a_readme_that_differs_from_the_generated_one_fails_the_check(self):
        holder, root = fake_root()
        self.addCleanup(holder.cleanup)
        with mock.patch.object(make_readmes, "ROOT", root), mock.patch("sys.argv", ["make_readmes.py"]):
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(make_readmes.main(), 0)
            spec = root / "ARMOR-SERVER" / "docs" / "structure.json"
            spec.write_text(json.dumps(structure_spec("ARMOR-SERVER", tests="1389 tests")), encoding="utf-8")
            err = io.StringIO()
            with mock.patch("sys.argv", ["make_readmes.py", "--check"]), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(err):
                self.assertEqual(make_readmes.main(), 1)
            self.assertIn("ARMOR-SERVER", err.getvalue())
            self.assertNotIn("ARMOR-NODE-HMI", err.getvalue())

    def test_the_trees_of_the_readmes_next_to_this_repository_are_the_generated_ones(self):
        from readme_src import _kit
        names = [name for name in ORDER if (REAL_ROOT / name / "docs" / "structure.json").is_file() and (REAL_ROOT / name / "README.md").is_file()]
        if len(names) < len(ORDER):   # the CI of this repository brings only ARMOR-COMMON: the comparison is for a workspace with the whole family (make_readmes.py --check makes it in the nightly run)
            self.skipTest("not every repository of the family is next to this one")
        for name in names:
            for code, file, *_ in LANGUAGES:
                text = (REAL_ROOT / name / file).read_text(encoding="utf-8").replace("\r\n", "\n")
                self.assertIn(_kit.tree_text(code, name), text, f"{name}/{file} does not carry the tree of docs/structure.json")


class MainTests(unittest.TestCase):
    def setUp(self):
        self.holder, self.root = fake_root()
        self.addCleanup(self.holder.cleanup)
        patcher = mock.patch.object(make_readmes, "ROOT", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)

    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with mock.patch("sys.argv", ["make_readmes.py", *argv]), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = make_readmes.main()
        return code, out.getvalue(), err.getvalue()

    def test_check_fails_when_the_readmes_are_missing_and_does_not_write_them(self):
        code, _out, err = self.run_main("--check")
        self.assertEqual(code, 1)
        self.assertIn("out of date", err)
        self.assertFalse((self.root / "ARMOR-NODE-RADAR" / "README.md").exists())

    def test_writing_then_checking_is_stable(self):
        code, out, _err = self.run_main()
        self.assertEqual(code, 0)
        self.assertIn(f"written: {len(ORDER) * 8}", out)
        code, out, _err = self.run_main("--check")
        self.assertEqual(code, 0)
        self.assertIn("current", out)

    def test_windows_line_endings_do_not_count_as_a_difference(self):
        self.run_main()
        path = self.root / "ARMOR-NODE-HMI" / "README.md"
        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        self.assertEqual(self.run_main("--check")[0], 0)

    def test_check_names_the_stale_file_after_a_manifest_changes(self):
        self.run_main()
        manifest = self.root / "ARMOR-SERVER" / "armor.project.json"
        manifest.write_text(json.dumps({"version": "9.9.9", "maturity": "functional", "stack": "x"}), encoding="utf-8")
        code, _out, err = self.run_main("--check")
        self.assertEqual(code, 1)
        stale = [line.strip() for line in err.splitlines()[1:]]
        self.assertEqual(len(stale), 8)
        self.assertTrue(all("ARMOR-SERVER" in line for line in stale), stale)

    def test_written_files_use_unix_line_endings(self):
        self.run_main()
        self.assertNotIn(b"\r\n", (self.root / "ARMOR-NODE-RADAR" / "README_jpn.md").read_bytes())


if __name__ == "__main__":
    unittest.main()
