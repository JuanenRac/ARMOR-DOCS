#!/usr/bin/env python3
"""ARMOR-DOCS - the figures of the documents, read from the repositories instead of typed.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

    python tools/doc_facts.py            # rewrite every marked figure of docs/*.md
    python tools/doc_facts.py --check    # fail when one is out of date (a figure whose source is not next to this repository is skipped, and said)
    python tools/doc_facts.py --list     # print every figure and its value
    python tools/doc_facts.py --import-measured REPORT.json   # write data/test_counts.json from the report of tools/test_count_reader.py (run in GitHub Actions)
    python tools/doc_facts.py --stale    # the rows verified in a version older than the one the repository has now
    python tools/doc_facts.py --structure --fix  # write the real figure after the bar of every {{fact:NAME|LAST}} of the structure.json files next to this repository
    python tools/doc_facts.py --structure  # the figures typed in the docs/structure.json of the repositories (tests, test modules, JSON Schemas, conformance payloads) against the real ones (--check does it too)

A figure in a document is written between two markers, which stay invisible when the page is rendered:

    <!--fact:vectors-->1334<!--/fact--> conformance vectors

The name says where the number comes from:

    vectors              every conformance vector of ARMOR-COMMON         vectors:network   the vectors of one schema (conformance/network.json); vectors:a+b adds those of several
    schemas              the JSON Schemas of ARMOR-COMMON                 openapi_paths     the paths of the OpenAPI file of the server
    openapi_operations   the operations (method and path) of that file
    conformance_files    the conformance files of ARMOR-COMMON (one per message)
    security_settings    the settings of the security file of ARMOR-SERVER (the keys of SECURITY_DEFAULTS in src/security_settings.ts)
    studio_security_options  the options the security screen of ARMOR-STUDIO offers (the entries of OPTIONS in src/SecurityPanel.tsx)
    tests:ARMOR-X        the test functions (`def test_`) of the Python tests of a repository (the count `python -m unittest discover` prints); ARMOR-DEVOPS keeps them in scripts/test_*.py
    unittest:ARMOR-X     the same figure under the name of the runner
                         (tests, unittest, kotlin_tests and tests_all follow the number MEASURED in GitHub Actions when data/test_counts.json has an exact one for the repository:
                         measured + the tests added or removed since, see `--import-measured`; without a measure they are the scan above)
    swift_tests:ARMOR-X  the XCTest functions (`func test`) of the Swift package tests (`Tests/ArmorCoreTests/`), the ones `swift test` runs
    ctest_cpp:ARMOR-X    the host test programs a node registers with CTest (`add_test` in tests/CMakeLists.txt, each name once, without the Python checks)
    ctest_python:ARMOR-X the Python checks that file registers with CTest
    version:ARMOR-X      the version in the manifest of a repository
    test_modules:ARMOR-X the test files (`tests/test_*.py`) of a Python repository
    tests_in:ARMOR-X:test_y.py  the test functions of one test file of a repository

The descriptions of a repository's docs/structure.json may carry a figure too, as `{{fact:NAME|LAST}}` (LAST is the figure it had when last written: tools/make_structure.py draws the
picture and the tree with the real figure where this tool and its source are next to the repository, and with LAST everywhere else, so a repository still builds on its own);
`--structure` fails when a LAST is not the real figure and `--structure --fix` rewrites it.

A row of the capability matrix says in which version it was verified with `<!--verified:ARMOR-NODE-RADAR 0.8.0.1-->` after its evidence. `--check` fails when that version is newer than the one the
repository has now (a typo or a row ahead of its repository), and `--stale` lists the rows whose repository has moved on since, so that a later change that could invalidate them is not forgotten.

The numbers are read from what is committed in the repository (git HEAD), the same state the CI of this repository fetches, so a file another person is editing and has not
committed yet does not move a document; ARMOR_FACTS_SOURCE=worktree reads the working tree instead.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FAMILY = ROOT.parent
DOCS = ROOT / "docs"
VERIFIED = re.compile(r"<!--verified:(ARMOR-[A-Z0-9-]+) (\d+(?:\.\d+){1,3})-->")
TESTS_NEXT_TO_SCRIPTS = {"ARMOR-DEVOPS"}
MARKER = re.compile(r"<!--fact:([A-Za-z0-9_:.\-]+)-->(.*?)<!--/fact-->", re.S)


class Unavailable(Exception):
    """The repository a figure is read from is not next to this one."""


def _repo(name: str) -> Path:
    path = FAMILY / name
    if not (path / "armor.project.json").exists():
        raise Unavailable(f"{name} is not next to ARMOR-DOCS")
    return path


def _worktree() -> bool:
    return os.environ.get("ARMOR_FACTS_SOURCE", "").lower() == "worktree"


def _tracked(repo: Path, folder: str, suffix: str) -> dict[str, str]:
    """The text of every file of `folder` with `suffix`, as committed (or as in the working tree when asked)."""
    files: dict[str, str] = {}
    if not _worktree() and (repo / ".git").exists():
        listing = subprocess.run(["git", "-C", str(repo), "ls-tree", "--name-only", "HEAD", folder.rstrip("/") + "/"], capture_output=True, text=True, encoding="utf-8")
        if listing.returncode == 0 and listing.stdout.strip():
            for name in listing.stdout.split("\n"):
                if name.endswith(suffix):
                    shown = subprocess.run(["git", "-C", str(repo), "show", f"HEAD:{name}"], capture_output=True, text=True, encoding="utf-8")
                    if shown.returncode == 0:
                        files[Path(name).name] = shown.stdout
            if files:
                return files
    for path in sorted((repo / folder).glob("*" + suffix)):
        files[path.name] = path.read_text(encoding="utf-8")
    return files


def vectors(kind: str | None = None) -> int:
    files = _tracked(_repo("ARMOR-COMMON"), "conformance", ".json")
    if kind:
        if f"{kind}.json" not in files:
            raise KeyError(f"no conformance file {kind}.json")
        files = {f"{kind}.json": files[f"{kind}.json"]}
    return sum(len(json.loads(text)["vectors"]) for text in files.values())


def schemas() -> int:
    return len(_tracked(_repo("ARMOR-COMMON"), "src/armor_common/schemas", ".schema.json"))


def conformance_files() -> int:
    return len(_tracked(_repo("ARMOR-COMMON"), "conformance", ".json"))


def _entries(repository: str, folder: str, suffix: str, name: str, start: str, end: str, entry: str) -> int:
    """How many lines matching `entry` sit between the line that matches `start` and the first line that matches `end` after it."""
    text = _tracked(_repo(repository), folder, suffix).get(name)
    if text is None:
        raise Unavailable(f"{repository} has no {folder}/{name}")
    begin = re.search(start, text, re.M)
    if begin is None:
        raise Unavailable(f"{folder}/{name} of {repository} has no block that starts with {start!r}")
    block = text[begin.end():]
    close = re.search(end, block, re.M)
    if close is None:
        raise Unavailable(f"the block of {folder}/{name} of {repository} does not end")
    return len(re.findall(entry, block[: close.start()], re.M))


def security_settings() -> int:
    return _entries("ARMOR-SERVER", "src", ".ts", "security_settings.ts", r"^export const SECURITY_DEFAULTS\b.*$", r"^\}\)", r'^\s+"[A-Za-z0-9_.]+":')


def studio_security_options() -> int:
    return _entries("ARMOR-STUDIO", "src", ".tsx", "SecurityPanel.tsx", r"^const OPTIONS\b.*$", r"^\];", r'^\s+\{ key: "[A-Za-z0-9_.]+"')


def openapi_paths() -> int:
    text = _tracked(_repo("ARMOR-COMMON"), "openapi", ".yaml").get("armor-server.yaml")
    if text is None:
        raise Unavailable("openapi/armor-server.yaml is missing")
    section = text.split("\npaths:", 1)[1]
    following = re.search(r"\n[A-Za-z]\w*:", section)
    section = section[: following.start()] if following else section
    return len(re.findall(r"^  /", section, re.M))


def openapi_operations() -> int:
    text = _tracked(_repo("ARMOR-COMMON"), "openapi", ".yaml").get("armor-server.yaml")
    if text is None:
        raise Unavailable("openapi/armor-server.yaml is missing")
    section = text.split("\npaths:", 1)[1]
    following = re.search(r"\n[A-Za-z]\w*:", section)
    section = section[: following.start()] if following else section
    return len(re.findall(r"^    (?:get|put|post|delete|patch):", section, re.M))


def tests(repository: str) -> int:
    """The test functions of a Python repository: every `def test_` of the files under tests/ as committed (ARMOR-DEVOPS keeps its tests next to its scripts: the scripts/test_*.py files)."""
    if repository in TESTS_NEXT_TO_SCRIPTS:
        files = {name: text for name, text in _tracked(_repo(repository), "scripts", ".py").items() if name.startswith("test_")}
    else:
        files = _tracked(_repo(repository), "tests", ".py")
    if not files:
        raise Unavailable(f"{repository} has no Python tests")
    return sum(len(re.findall(r"^\s*(?:async )?def test_", text, re.M)) for text in files.values())


def kotlin_tests(repository: str) -> int:
    """The `@Test` functions of the Kotlin test files (`*Test.kt` under any `src/test/` folder) of a repository, as committed (or as in the working tree when asked)."""
    repo = _repo(repository)
    names: list[str] = []
    if not _worktree() and (repo / ".git").exists():
        listing = subprocess.run(["git", "-C", str(repo), "ls-tree", "-r", "--name-only", "HEAD"], capture_output=True, text=True, encoding="utf-8")
        if listing.returncode == 0:
            names = [name for name in listing.stdout.split(chr(10)) if name.endswith("Test.kt") and "src/test/" in name]
        texts = []
        for name in names:
            shown = subprocess.run(["git", "-C", str(repo), "show", f"HEAD:{name}"], capture_output=True, text=True, encoding="utf-8")
            if shown.returncode == 0:
                texts.append(shown.stdout)
    else:
        texts = [path.read_text(encoding="utf-8") for path in sorted(repo.rglob("*Test.kt")) if "src/test/" in path.as_posix()]
    if not texts:
        raise Unavailable(f"{repository} has no Kotlin tests")
    return sum(len(re.findall(r"^\s*@Test(?![A-Za-z])", text, re.M)) for text in texts)


def swift_tests(repository: str) -> int:
    """The XCTest functions (`func test...`) of the Swift package tests (`*.swift` under any `Tests/ArmorCoreTests/` folder) of a repository: the ones `swift test` runs, as committed (or as in the working tree when asked)."""
    repo = _repo(repository)
    texts: list[str] = []
    if not _worktree() and (repo / ".git").exists():
        listing = subprocess.run(["git", "-C", str(repo), "ls-tree", "-r", "--name-only", "HEAD"], capture_output=True, text=True, encoding="utf-8")
        if listing.returncode == 0:
            for name in listing.stdout.split(chr(10)):
                if name.endswith(".swift") and "Tests/ArmorCoreTests/" in name:
                    shown = subprocess.run(["git", "-C", str(repo), "show", f"HEAD:{name}"], capture_output=True, text=True, encoding="utf-8")
                    if shown.returncode == 0:
                        texts.append(shown.stdout)
    else:
        texts = [path.read_text(encoding="utf-8") for path in sorted(repo.rglob("*.swift")) if "Tests/ArmorCoreTests/" in path.as_posix()]
    if not texts:
        raise Unavailable(f"{repository} has no Swift package tests")
    return sum(len(re.findall(r"^\s*func test\w*\(", text, re.M)) for text in texts)


def _unroll(loop: re.Match) -> str:
    """The body of a CMake `foreach` over a plain list, written once per item."""
    variable, items, body = loop.groups()
    return "".join(body.replace("${" + variable + "}", item) for item in items.split())


def _ctest(repository: str, python: bool) -> int:
    """The tests registered with CTest in tests/CMakeLists.txt, by name: the two branches of an if/else that register the same test count once."""
    text = _tracked(_repo(repository), "tests", ".txt").get("CMakeLists.txt")
    if text is None:
        raise Unavailable(f"{repository} has no tests/CMakeLists.txt")
    # a test registered inside a loop, `foreach(name a b)` with `add_test(NAME ${name} ...)`, is one test per item
    text = re.sub(r"^[ \t]*foreach\(\s*(\w+)\s+([^)$]*)\)(.*?)^[ \t]*endforeach\([^)]*\)", _unroll, text, flags=re.M | re.S)
    names: dict[str, bool] = {}
    for match in re.finditer(r"^\s*add_test\(\s*NAME\s+(\S+)\s+COMMAND\s+([^\n]*)$", text, re.M):
        names.setdefault(match.group(1), "Python3_EXECUTABLE" in match.group(2))
    return sum(1 for is_python in names.values() if is_python == python)


def version(repository: str) -> str:
    return str(json.loads((_repo(repository) / "armor.project.json").read_text(encoding="utf-8"))["version"])


MEASURED_FILE = ROOT / "data" / "test_counts.json"
# the figures that count tests, and the kinds of suite of the report that make them up
MEASURED_KINDS = {"tests": ("python",), "unittest": ("python",), "kotlin_tests": ("kotlin",), "tests_all": ("python", "kotlin")}


def _measured_row(repository: str) -> dict | None:
    try:
        return json.loads(MEASURED_FILE.read_text(encoding="utf-8"))["repos"].get(repository)
    except (OSError, ValueError, KeyError):
        return None


def _followed(base: str, repository: str, scan: int) -> int:
    """The number measured in GitHub Actions, moved by what the scan of the committed tests says changed since (measured + scan now - scan then); the scan itself without an exact measure."""
    row = _measured_row(repository)
    kinds = MEASURED_KINDS[base]
    then = (row or {}).get("fact_scan", {}).get(base)
    if not row or then is None or any(kind not in row.get("exact_kinds", []) for kind in kinds):
        return scan
    return sum(row["kinds"][kind] for kind in kinds) + scan - then


def value(name: str) -> str:
    """The value of the figure `name`; raises Unavailable when its source is not there and KeyError for a name that means nothing."""
    base, _, argument = name.partition(":")
    if base in MEASURED_KINDS and argument:
        return str(_followed(base, argument, int(_scan_value(name))))
    return _scan_value(name)


def import_measured(report_path: str) -> int:
    """Write data/test_counts.json: the exact counts of the report plus, for each repository, what the scan says now (the point the later changes are followed from)."""
    report = json.loads(Path(report_path).read_text(encoding="utf-8"))
    repos = {}
    for repository, row in sorted(report["repos"].items()):
        if not row.get("exact_kinds"):
            continue
        scans = {}
        for base in MEASURED_KINDS:
            try:
                scans[base] = int(_scan_value(f"{base}:{repository}"))
            except (Unavailable, KeyError):
                pass
        repos[repository] = {"kinds": row["kinds"], "exact_kinds": row["exact_kinds"], "fact_scan": scans}
    MEASURED_FILE.parent.mkdir(exist_ok=True)
    MEASURED_FILE.write_text(json.dumps({"schema": 1, "measured_in": report.get("measured_in"), "repos": repos}, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"TEST_COUNTS_IMPORTED repositories={len(repos)}")
    return 0


def _scan_value(name: str) -> str:
    base, _, argument = name.partition(":")
    if base == "vectors":
        return str(sum(vectors(part) for part in argument.split("+")) if argument else vectors())
    if base == "schemas" and not argument:
        return str(schemas())
    if base == "conformance_files" and not argument:
        return str(conformance_files())
    if base == "security_settings" and not argument:
        return str(security_settings())
    if base == "studio_security_options" and not argument:
        return str(studio_security_options())
    if base == "openapi_paths" and not argument:
        return str(openapi_paths())
    if base == "openapi_operations" and not argument:
        return str(openapi_operations())
    if base in ("tests", "unittest") and argument:
        return str(tests(argument))
    if base == "kotlin_tests" and argument:
        return str(kotlin_tests(argument))
    if base == "swift_tests" and argument:
        return str(swift_tests(argument))
    if base == "tests_all" and argument:
        return str(tests(argument) + kotlin_tests(argument))
    if base in ("ctest_cpp", "ctest_python") and argument:
        return str(_ctest(argument, base == "ctest_python"))
    if base == "version" and argument:
        return version(argument)
    if base == "test_modules" and argument:
        return str(test_modules(argument))
    if base == "tests_in" and argument.count(":") == 1:
        return str(tests_in(*argument.split(":")))
    raise KeyError(name)


STRUCTURE_RULES = (
    # (name of the entry, what its English text must start with, the figure it states, how to read it)
    ("tests/", re.compile(r"^(\d+) tests?\b"), "tests"),
    ("tests/", re.compile(r"\bin (\d+) modules?\b"), "test modules"),
    ("schemas/", re.compile(r"^(\d+) JSON Schemas?\b"), "schemas"),
    ("conformance/", re.compile(r"^(\d+) accepted and rejected payloads\b"), "vectors"),
)


def test_modules(repository: str) -> int:
    """The test files of a Python repository (tests/test_*.py as committed)."""
    files = [name for name in _tracked(_repo(repository), "tests", ".py") if name.startswith("test_")]
    if not files:
        raise Unavailable(f"{repository} has no Python tests")
    return len(files)


def tests_in(repository: str, filename: str) -> int:
    """The test functions of one test file of a Python repository (as committed)."""
    folder = "scripts" if repository in TESTS_NEXT_TO_SCRIPTS else "tests"
    text = _tracked(_repo(repository), folder, ".py").get(filename)
    if text is None:
        raise Unavailable(f"{repository} has no {folder}/{filename}")
    return len(re.findall(r"^\s*(?:async )?def test_", text, re.M))


STRUCTURE_FACT = re.compile(r"\{\{fact:([A-Za-z0-9_:.\-]+)\|([^{}|]*)\}\}")


_SEEN: dict[tuple[str, str, bool], str | Exception] = {}


def _once(name: str) -> str:
    """The figure `name`, read once per run and per place it is read from (the same figure stands in every language of every structure file); what could not be read is raised again."""
    key = (name, str(FAMILY), _worktree())
    if key not in _SEEN:
        try:
            _SEEN[key] = value(name)
        except (Unavailable, KeyError) as problem:
            _SEEN[key] = problem
    found = _SEEN[key]
    if isinstance(found, Exception):
        raise found
    return found


def structure_facts(repository: str, text: str) -> tuple[str, list[str]]:
    """The text of a structure.json with every `{{fact:NAME|LAST}}` written as its real figure (as LAST where the source is not here), and the markers whose LAST is not the real figure."""
    problems: list[str] = []

    def replace(match: re.Match[str]) -> str:
        try:
            real = _once(match.group(1))
        except Unavailable:
            return match.group(2)
        except KeyError:
            problems.append(f"{repository}: docs/structure.json has the figure {{{{fact:{match.group(1)}}}}}, which means nothing")
            return match.group(2)
        if real != match.group(2):
            problems.append(f"{repository}: docs/structure.json says {{{{fact:{match.group(1)}|{match.group(2)}}}}} but the figure is {real} (python tools/doc_facts.py --structure --fix)")
        return real

    return STRUCTURE_FACT.sub(replace, text), problems


def fix_structure(repositories: list[str] | None = None) -> list[str]:
    """Write the real figure after the bar of every marker of the structure.json files in the working trees next to this repository; the files it changed."""
    names = repositories if repositories is not None else sorted(path.name for path in FAMILY.glob("ARMOR-*") if (path / "armor.project.json").exists())
    changed: list[str] = []
    for repository in names:
        path = FAMILY / repository / "docs" / "structure.json"
        if not path.is_file():
            continue
        with open(path, encoding="utf-8", newline="") as handle:
            text = handle.read()

        def replace(match: re.Match[str]) -> str:
            try:
                return "{{fact:" + match.group(1) + "|" + _once(match.group(1)) + "}}"
            except (Unavailable, KeyError):
                return match.group(0)

        new = STRUCTURE_FACT.sub(replace, text)
        if new != text:
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(new)
            changed.append(repository)
    return changed


def _structure_entries(node: object):
    """Every entry (a dict with a plain `name` and a `desc` per language) of a structure.json, at any depth."""
    if isinstance(node, dict):
        if isinstance(node.get("name"), str) and isinstance(node.get("desc"), dict):
            yield node
        for child in node.values():
            yield from _structure_entries(child)
    elif isinstance(node, list):
        for child in node:
            yield from _structure_entries(child)


def structure_problems(repositories: list[str] | None = None) -> list[str]:
    """The figures typed in docs/structure.json (tests, test modules, JSON Schemas, payloads) that are not the real ones, and the languages whose text does not carry the same figure
    as the English one. A repository whose figure cannot be read here (its tests are not Python, or it is not next to this one) is skipped."""
    names = repositories if repositories is not None else sorted(path.name for path in FAMILY.glob("ARMOR-*") if (path / "armor.project.json").exists())
    problems: list[str] = []
    for repository in names:
        try:
            text = _tracked(_repo(repository), "docs", ".json").get("structure.json")
        except Unavailable:
            continue
        if text is None:
            continue
        text, marker_problems = structure_facts(repository, text)
        problems.extend(marker_problems)
        for entry in _structure_entries(json.loads(text)):
            english = entry["desc"].get("en", "")
            for name, pattern, figure in STRUCTURE_RULES:
                match = pattern.search(english) if entry["name"] == name else None
                if match is None:
                    continue
                try:
                    if figure == "tests":
                        real = _followed("tests", repository, tests(repository))   # the measured number, as the READMEs say it
                    elif figure == "test modules":
                        real = test_modules(repository)
                    elif figure == "schemas":
                        real = schemas()
                    else:
                        real = vectors()
                except Unavailable:
                    continue
                if int(match.group(1)) != real:
                    problems.append(f"{repository}: docs/structure.json says {match.group(1)} {figure} in {entry['name']} but the repository has {real}")
                for language, words in entry["desc"].items():
                    if match.group(1) not in re.findall(r"\d+", str(words)):
                        problems.append(f"{repository}: docs/structure.json {entry['name']} does not carry the figure {match.group(1)} in {language}")
    return problems


def render(text: str) -> tuple[str, list[str], list[str]]:
    """The text with every figure brought up to date, the figures that changed and the ones that could not be read."""
    changed: list[str] = []
    skipped: list[str] = []

    def replace(match: re.Match[str]) -> str:
        name = match.group(1)
        try:
            current = value(name)
        except Unavailable as problem:
            skipped.append(f"{name} ({problem})")
            return match.group(0)
        if match.group(2) != current:
            changed.append(f"{name}: {match.group(2)} -> {current}")
        return f"<!--fact:{name}-->{current}<!--/fact-->"

    return MARKER.sub(replace, text), changed, skipped


def _parts(text: str) -> tuple[int, ...]:
    return tuple(int(piece) for piece in text.split("."))


def verified(text: str) -> list[tuple[str, str, str | None]]:
    """The `verified` markers of a text as (repository, version verified, version now); the last is None when the repository is not next to this one."""
    found = []
    for match in VERIFIED.finditer(text):
        try:
            current: str | None = version(match.group(1))
        except Unavailable:
            current = None
        found.append((match.group(1), match.group(2), current))
    return found


def verified_problems(text: str) -> list[str]:
    return [f"{repo} {then} is newer than the version of the repository ({now})" for repo, then, now in verified(text) if now and _parts(then) > _parts(now)]


def documents() -> list[Path]:
    return sorted(DOCS.glob("*.md"))


def main(argv: list[str]) -> int:
    check = "--check" in argv
    if "--import-measured" in argv:
        return import_measured(argv[argv.index("--import-measured") + 1])
    if "--stale" in argv:
        for path in documents():
            for repo, then, now in verified(path.read_text(encoding="utf-8")):
                if now and _parts(then) < _parts(now):
                    print(f"{path.name}: verified in {repo} {then}, now {now}")
        return 0
    if "--list" in argv:
        names = sorted({m.group(1) for path in documents() for m in MARKER.finditer(path.read_text(encoding="utf-8"))})
        for name in names:
            try:
                print(f"{name:32} {value(name)}")
            except Unavailable as problem:
                print(f"{name:32} unavailable ({problem})")
        return 0
    if "--structure" in argv:
        if "--fix" in argv:
            for repository in fix_structure():
                print("FIXED " + repository)
        found = structure_problems()
        for item in found:
            print("FAIL " + item)
        print("STRUCTURE_FIGURES=" + ("FAIL" if found else "CURRENT"))
        return 1 if found else 0
    failed = False
    if check:
        for item in structure_problems():
            print("FAIL " + item)
            failed = True
    for path in documents():
        with open(path, encoding="utf-8", newline="") as handle:
            text = handle.read()
        try:
            new, changed, skipped = render(text)
        except KeyError as unknown:
            print(f"FAIL {path.name}: the figure {unknown} means nothing")
            failed = True
            continue
        for item in verified_problems(text):
            print(f"FAIL {path.name}: {item}")
            failed = True
        for item in skipped:
            print(f"SKIP {path.name}: {item}")
        if not changed:
            continue
        for item in changed:
            print(f"{'FAIL' if check else 'FIX '} {path.name}: {item}")
        if check:
            failed = True
        else:
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(new)
    if check:
        print("DOC_FACTS=" + ("FAIL" if failed else "CURRENT"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
