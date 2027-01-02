#!/usr/bin/env python3
"""Render the README of every A.R.M.O.R. repository in the eight languages of the family.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

Every repository is described once, in tools/readme_src/repos/<REPOSITORY>.py: the FACTS that do not depend on the language (the badges, the diagram, the commands, the structure) and the
TEXT of each language. The words around every README and the one-line description of each repository are in tools/readme_src/ui.py. The eight files of a repository are rendered
from the same data, so they can never drift apart in structure: README.md (English) and README_spa / _fra / _ita / _deu / _zho / _jpn / _por.

A repository written in the universal layout (the 22 sections of SECTIONS, in a fixed order, the same in all four families) says so in its source with
FACTS["layout"] == "universal" (ARMOR_VOICE_AI.py is the model). FACTS then holds the emoji, the badges, the license badge and the traffic lights; every language of TEXT
holds the tagline, the honesty paragraph, the rows of At a glance after Version and Maturity ("glance"), the notes of Project status ("status"), the text of each section that
the author writes ("body": overview, role, architecture, features, security, interfaces, configuration, quickstart, testing, build, troubleshooting, structure, roadmap; a
section that does not apply is left out), the repository's own documents ("docs"), the first rule of Contributing ("contributing_first") and what follows the shared sentence of
Languages ("languages_extra"). Related Projects, Documentation (matrix, catalogue, changelog), AUTHOR, LICENSE, the "Jump to" line and the words of every section come from ui.py.
tools/universal_readme_check.py (canonical in ARMOR-COMMON) says what is still missing from the layout.

    python tools/make_readmes.py          # write the READMEs
    python tools/make_readmes.py --check  # fail when one is out of date
"""
from __future__ import annotations

import argparse
import importlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from readme_src import shots  # noqa: E402
from readme_src.shots import HEADING as SHOTS_HEADING  # noqa: E402
from readme_src.ui import RELATED, UI  # noqa: E402
from readme_src._kit import with_trees  # noqa: E402
from registry import NAMES  # noqa: E402
import doc_facts  # noqa: E402

_FACTS: dict = {}


def fact(name: str) -> str:
    """A figure, read once per run (each read asks git)."""
    if name not in _FACTS:
        _FACTS[name] = doc_facts.value(name)
    return _FACTS[name]

ROOT = Path(__file__).resolve().parents[2]
GITHUB_OWNER = "JuanenRac"
# a repository whose README is written by hand in the universal layout keeps its eight files in readme_src/verbatim/<REPOSITORY>/ (README.md, README_spa.md ...);
# only {{VERSION}} and {{MATURITY_COLOR}} are filled in (the files end in .tpl so the link checks do not read them as the README of this repository), so the version still comes from the manifest and never from a hand
VERBATIM = Path(__file__).resolve().parent / "readme_src" / "verbatim"

# code, README file name, flag and name of each language, in the order of the language bar
LANGUAGES = [
    ("en", "README.md", "🇺🇸", "English"), ("es", "README_spa.md", "🇪🇸", "Español"), ("fr", "README_fra.md", "🇫🇷", "Français"),
    ("it", "README_ita.md", "🇮🇹", "Italiano"), ("de", "README_deu.md", "🇩🇪", "Deutsch"), ("zh", "README_zho.md", "🇨🇳", "简体中文"),
    ("ja", "README_jpn.md", "🇯🇵", "日本語"), ("pt", "README_por.md", "🇵🇹", "Português"),
]
# the order of the repositories in the family list (every repository of the family appears in it): the order of the registry of ARMOR-COMMON
ORDER = list(NAMES)
SECTION_ICONS = ["🔒", "🌐", "⚙️"]


def load(name: str):
    return importlib.import_module(f"readme_src.repos.{name.replace('-', '_')}")


MATURITY_COLOR = {"scaffolding": "FFB020", "functional": "00E5FF", "established": "2EA44F", "production": "1F883D"}


def manifest(name: str) -> dict:
    return json.loads((ROOT / name / "armor.project.json").read_text(encoding="utf-8"))


def glance(name: str, language: str, info: dict, facts: dict, text: dict, ui: dict) -> str:
    """A small table with the facts that go stale first: version and maturity (from the manifest), the tests, the stack and what has run on real hardware."""
    if "hardware" not in text:
        return ""
    rows = [(ui["g_version"], f"`{info['version']}`"), (ui["g_maturity"], ui["m_" + info["maturity"]])]
    if facts.get("tests"):
        rows.append((ui["g_tests"], text.get("tests", facts["tests"])))   # a language may word it (text["tests"]); the number is the same
    rows.append((ui["g_stack"], info.get("stack", "")))
    rows.append((ui["g_hardware"], text["hardware"]))
    body = "\n".join(f"| {a} | {b} |" for a, b in rows)
    return f"## 📋 {ui['glance']}\n\n| | |\n|---|---|\n{body}\n\n"


LIGHTS = {"green": "🟢", "yellow": "🟡", "orange": "🟠", "red": "🔴"}


def status_table(name: str, facts: dict, text: dict, ui: dict) -> str:
    """The traffic-light table of a repository: one line per part (software, tests, documentation, hardware...), the light and what it means here.
    The areas and their lights are the same in every language (facts["status"]); the notes are the words of each language (text["status"]); an area that
    is not one of the common ones brings its own name in text["status_names"]."""
    rows = facts.get("status")
    if not rows:
        return ""
    notes, names = text["status"], text.get("status_names", {})
    lines = [f"## 🚦 {ui['status']}", "", ui["status_intro"], "",
             " · ".join(f"{LIGHTS[level]} {ui['lv_' + level]}" for level in LIGHTS), "",
             f"| {ui['status_area']} | {ui['status_state']} | {ui['status_note']} |", "|---|---|---|"]
    for key, level in rows:
        label = names.get(key) or ui["a_" + key]
        lines.append(f"| {label} | {LIGHTS[level]} | {notes[key]} |")
    return "\n".join(lines) + "\n\n"

def status_problems(names=None) -> list[str]:
    """What is wrong with the status tables: every repository of the registry must have one, with a known light and a note in each language for every row."""
    problems: list[str] = []
    for name in (names if names is not None else ORDER):
        if (VERBATIM / name).is_dir():
            problems += verbatim_problems(name)
            continue
        data = load(name)
        rows = data.FACTS.get("status")
        if not rows:
            problems.append(f"{name}: no status table (FACTS['status'])")
            continue
        areas = [area for area, _ in rows]
        if len(set(areas)) != len(areas):
            problems.append(f"{name}: an area is listed twice in the status table")
        for area, level in rows:
            if level not in LIGHTS:
                problems.append(f"{name}: unknown light {level!r} for {area}")
        for code, *_ in LANGUAGES:
            text, ui = data.TEXT[code], UI[code]
            notes, own = text.get("status", {}), text.get("status_names", {})
            for area in areas:
                if not str(notes.get(area, "")).strip():
                    problems.append(f"{name}: no {code} note for the status area {area}")
                if not own.get(area) and "a_" + area not in ui:
                    problems.append(f"{name}: no {code} name for the status area {area}")
            for area in notes:
                if area not in areas:
                    problems.append(f"{name}: a {code} note for {area}, which is not a row of the table")
    return problems


def verbatim_file(name: str, language: str) -> Path | None:
    """The hand-written README of a repository in one language, or None when the repository is rendered from its FACTS and TEXT."""
    file = next(file for code, file, *_ in LANGUAGES if code == language)
    path = VERBATIM / name / (file + ".tpl")
    return path if path.is_file() else None


def verbatim_render(name: str, language: str) -> str | None:
    path = verbatim_file(name, language)
    if path is None:
        return None
    info = manifest(name)
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    return text.replace("{{VERSION}}", info["version"]).replace("{{MATURITY_COLOR}}", MATURITY_COLOR[info["maturity"]])


def verbatim_problems(name: str) -> list[str]:
    """A hand-written README must exist in the eight languages, have the status table and the same level-two headings (emoji) in the same order in every language."""
    problems: list[str] = []
    headings: dict[str, list[str]] = {}
    for code, file, *_ in LANGUAGES:
        path = verbatim_file(name, code)
        if path is None:
            problems.append(f"{name}: {file} is missing from readme_src/verbatim/{name}")
            continue
        text = path.read_text(encoding="utf-8").replace("\r\n", "\n")  # the template itself: the check needs no manifest, so it runs in a checkout of this repository alone
        if "## 🚦" not in text:
            problems.append(f"{name}: {file} has no project status table")
        unknown = set(re.findall(r"\{\{[A-Z_]+\}\}", text)) - {"{{VERSION}}", "{{MATURITY_COLOR}}"}
        if unknown:
            problems.append(f"{name}: {file} has a placeholder that is not known: {', '.join(sorted(unknown))}")
        headings[code] = [m.group(1) for m in re.finditer(r"(?m)^## (\S+)", text)]
    reference = headings.get("en")
    for code, found in headings.items():
        if reference is not None and found != reference:
            problems.append(f"{name}: the level-two headings of the {code} README do not match the English one")
    return problems


# The universal layout: the 22 sections of every README of the four families, in this order and with these icons. A section that does not apply to a repository is left
# out and the order of the others does not change. The names come from UI (s_<id>) in each language; the icon is the same in all of them.
SECTIONS = [
    ("glance", "📋"), ("status", "🚦"), ("overview", "🎯"), ("role", "🧩"), ("architecture", "🏛️"), ("screenshots", "🖼️"), ("features", "✨"),
    ("security", "🔒"), ("interfaces", "🔌"), ("configuration", "⚙️"), ("quickstart", "🚀"), ("testing", "🧪"), ("build", "🏗️"),
    ("troubleshooting", "🩺"), ("structure", "📂"), ("roadmap", "🗺️"), ("languages", "🌍"), ("related", "🔗"), ("documentation", "📚"),
    ("contributing", "🤝"), ("author", "👤"), ("license", "📜"),
]
ICON = dict(SECTIONS)
# the sections whose text the author writes, in the order of the layout (the others are generated from the manifest, the tables and the words of UI)
BODY_SECTIONS = ["overview", "role", "architecture", "features", "security", "interfaces", "configuration", "quickstart", "testing", "build",
                 "troubleshooting", "structure", "roadmap"]
# the sections that the 'Jump to' line links to when the README has them
JUMP_SECTIONS = ["overview", "architecture", "features", "security", "interfaces", "configuration", "quickstart", "testing", "troubleshooting", "structure", "related"]


def github_anchor(heading: str) -> str:
    """The anchor GitHub gives to a heading: lower case, only letters, digits, underscores, hyphens and spaces, spaces turned into hyphens."""
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def section_title(code: str, section: str) -> str:
    ui = UI[code]
    word = ui.get("s_" + section) or (SHOTS_HEADING[code] if section == "screenshots" else "")
    return f"{ICON[section]} {word}"


def render_universal(name: str, language: str, data) -> str:
    """The README of a repository written in the universal layout (FACTS["layout"] == "universal"): header, At a glance, Project status, then the sections of SECTIONS."""
    facts, text, ui = data.FACTS, data.TEXT[language], UI[language]
    info = manifest(name)
    badges = [badge for badge in facts["badges"] if badge[0] not in ("Maturity", "Version")]
    badges.append(["Version", info["version"], "0f6cbd"])
    badges.append(["Maturity", info["maturity"], MATURITY_COLOR[info["maturity"]]])
    alts = ui["u_alts"]
    license_alt = facts.get("license_alt") or alts["License"]
    badge_html = f'  <img src="https://img.shields.io/badge/{facts["license_badge"]}.svg" alt="{license_alt}">\n' + "\n".join(
        f'  <img src="https://img.shields.io/badge/{label}-{value}-{color}.svg" alt="{alts.get(label, label)}">' for label, value, color in badges)
    bar = " |\n  ".join(f"{flag} <b>{title}</b>" if code == language else f'<a href="{file}">{flag} {title}</a>' for code, file, flag, title in LANGUAGES)
    emoji = facts["emoji"]
    bodies = text["body"]
    present = [section for section, _ in SECTIONS]
    present = [section for section in present if section in ("glance", "status", "related", "documentation", "contributing", "author", "license", "languages")
               or section in bodies or (section == "screenshots" and shots.has(ROOT / name))]
    headings = {section: section_title(language, section) for section in present}
    links = " · ".join(f"[{ui['j_' + section]}](#{github_anchor(headings[section])})" for section in JUMP_SECTIONS if section in present)
    rows = [(ui["g_version"], f"`{info['version']}`"), (ui["g_maturity"], ui["m_" + info["maturity"]])] + [tuple(row) for row in text["glance"]]
    glance_text = "\n".join(f"| {a} | {b} |" for a, b in rows)
    out = [f'''<p align="center">
  <img src="images/ARMOR_BANNER.svg" alt="{ui['u_banner_alt'].format(name=name)}" width="100%">
</p>

# {emoji} {name}

<p align="center">
  {bar}
</p>

### {text['tagline']}

<p align="center">
{badge_html}
</p>

---

{ui['u_honesty_prefix']}{text['honest']}

---
''']
    out.append(f"## {headings['glance']}\n\n| | |\n|---|---|\n{glance_text}\n\n{ui['j_prefix']} {links}\n")
    notes = text["status"]
    cols = ui["u_status_cols"]
    status = [f"## {headings['status']}", "", ui["u_status_intro"], "", " · ".join(f"{LIGHTS[level]} {ui['u_lv'][level]}" for level in LIGHTS), "",
              f"| {cols[0]} | {cols[1]} | {cols[2]} |", "|---|---|---|"]
    status += [f"| {text.get('status_names', {}).get(key) or ui['a_' + key]} | {LIGHTS[level]} | {notes[key]} |" for key, level in facts["status"]]
    out.append("\n".join(status) + "\n")

    def repo_url(repo: str) -> str:
        return f"https://github.com/{GITHUB_OWNER}/{repo}"

    for section in present[2:]:
        if section in BODY_SECTIONS:
            out.append(f"## {headings[section]}\n\n{bodies[section].strip()}\n")
        elif section == "screenshots":
            out.append(f"## {headings[section]}\n\n{shots.section(language, ROOT / name)}\n")
        elif section == "languages":
            glue = "" if ui["l_text"].endswith("。") else " "
            extra = text.get("languages_extra", "")
            out.append(f"## {headings[section]}\n\n{ui['l_text']}{glue + extra if extra else ''}\n")
        elif section == "related":
            related = "\n".join(
                f"* **[{other}]({repo_url(other)})** - {ui['u_related'][other]}" if other != name else f"* **{other}**{ui['u_here']} - {ui['u_related'][other]}"
                for other in ORDER)
            out.append(f"## {headings[section]}\n\n{ui['u_family']}\n\n{related}\n")
        elif section == "documentation":
            matrix = "docs/CAPABILITY_MATRIX.md" if name == "ARMOR-DOCS" else f"{repo_url('ARMOR-DOCS')}/blob/main/docs/CAPABILITY_MATRIX.md"
            catalog = "docs/PROJECT_CATALOG.md" if name == "ARMOR-DOCS" else f"{repo_url('ARMOR-DOCS')}/blob/main/docs/PROJECT_CATALOG.md"
            items = list(text.get("docs", [])) + [f"[{ui['u_doc_matrix']}]({matrix})", f"[{ui['u_doc_catalog']}]({catalog})", f"[{ui['u_doc_changelog']}](CHANGELOG.md)"]
            out.append(f"## {headings[section]}\n\n" + "\n".join(f"* {item}" for item in items) + "\n")
        elif section == "contributing":
            items = text.get("contributing") or [text["contributing_first"], ui["c_readme"], ui["c_contract"], ui["c_honest"], ui["c_report"]]
            out.append(f"## {headings[section]}\n\n" + "\n".join(f"* {item}" for item in items) + "\n")
        elif section == "author":
            out.append(f"## {headings[section]}\n\n**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com\n")
        elif section == "license":
            out.append(f"## {headings[section]}\n\n{text.get('license_text') or ui['u_license_text']}\n")
    return "\n".join(out)


FACT_TOKEN = re.compile(r"\{\{fact:([A-Za-z0-9_:.+\-]+)\}\}")
# The figures a README states about the contracts, by the words that follow the number in each language: a figure typed in a source instead of written as {{fact:...}} must still
# be the real one, and the check fails when it is not (the figures drifted at every change and put the CI of this repository red).
FIGURE_WORDS = {
    "vectors": r"(?:conformance vectors?|vectores de conformidad|vecteurs de conformit[eé]|vettori di conformit[aà]|Konformit[aä]tsvektoren|vetores de conformidade|个一致性向量|個の適合ベクター|件の適合ベクター)",
    "openapi_operations": r"(?:operations|operaciones|op[ée]rations|operazioni|Operationen|opera[cç][oõ]es|个操作|操作)",
    "openapi_paths": r"(?:HTTP paths|paths|rutas HTTP|rutas|chemins HTTP|chemins|percorsi HTTP|percorsi|HTTP-Pfade|Pfade|caminhos HTTP|caminhos|条 HTTP 路径|条路径|个路径)",
}


def facts_in(text: str, where: str) -> str:
    """The text with every {{fact:NAME}} written as the current value of the figure; a figure whose source is not next to this repository is an error, never a guess."""
    def value(match: re.Match[str]) -> str:
        try:
            return fact(match.group(1))
        except doc_facts.Unavailable as problem:
            raise SystemExit(f"{where}: the figure {match.group(1)} cannot be read: {problem}") from None
        except KeyError:
            raise SystemExit(f"{where}: {{{{fact:{match.group(1)}}}}} names no figure") from None
    return FACT_TOKEN.sub(value, text)


def allowed(kind: str, real: str) -> set[str]:
    """The numbers that are right to state before the words of `kind`: the total, and for the vectors the count of each one schema (a README may speak of one message)."""
    key = "allowed:" + kind
    if key not in _FACTS:
        out = {real}
        if kind == "vectors":
            out |= {str(len(json.loads(text)["vectors"])) for text in doc_facts._tracked(doc_facts._repo("ARMOR-COMMON"), "conformance", ".json").values()}
        _FACTS[key] = out
    return _FACTS[key]


def typed_figure_problems(path: Path, text: str) -> list[str]:
    """The numbers typed in a rendered README that say how many vectors or paths there are and are not the real count."""
    problems = []
    for kind, words in FIGURE_WORDS.items():
        try:
            real = fact(kind)
        except doc_facts.Unavailable:
            continue
        for match in re.finditer(r"(?<![\d.,])(\d[\d.,]*)\s*" + words, text):
            if kind in ("openapi_paths", "openapi_operations"):   # a README may count the paths of its own API: only the sentences about the HTTP file of the contracts are checked
                line = text[text.rfind("\n", 0, match.start()) + 1:text.find("\n", match.end())]
                if "openapi" not in line.lower():
                    continue
            if match.group(1).replace(",", "").replace(".", "") not in allowed(kind, real):
                problems.append(f"{path.parent.name}: {match.group(0)!r} but the repository has {real} ({kind})")
    return problems


TYPED_PROBLEMS: list[str] = []


def render(name: str, language: str) -> str:
    """The README of a repository in a language: the figures written as {{fact:NAME}} are read from the repositories, and a figure typed by hand that is not the real one is remembered."""
    text = with_trees(render_text(name, language), ROOT)
    TYPED_PROBLEMS.extend(typed_figure_problems(Path(name) / "README.md", text))
    head = (f"<!-- =============================================================================\n{name}\nCopyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>\n"
            f"{'CERN-OHL-S-2.0 (designs, see LICENSE), GPL-3.0-or-later (code, see LICENSE-GPL)' if name == 'ARMOR-HARDWARE' else 'GPL-3.0-or-later - see LICENSE'}\n============================================================================= -->\n\n")
    return head + facts_in(text, f"{name}/{language}")


def render_text(name: str, language: str) -> str:
    fixed = verbatim_render(name, language)
    if fixed is not None:
        return fixed
    data = load(name)
    if data.FACTS.get("layout") == "universal":
        return render_universal(name, language, data)
    facts, text, ui = data.FACTS, data.TEXT[language], UI[language]
    emoji = text.get("emoji_own", facts["emoji"])
    info = manifest(name)
    # the version and the maturity are never written by hand: they come from the manifest of the repository, so a README cannot be behind its project
    badges = [badge for badge in text.get("badges_own", facts["badges"]) if badge[0] not in ("Maturity", "Version")]
    badges.append(["Version", info["version"], "0f6cbd"])
    badges.append(["Maturity", info["maturity"], MATURITY_COLOR[info["maturity"]]])
    badge_html = "\n".join(f'  <img src="https://img.shields.io/badge/{label}-{value}-{color}.svg" alt="{label}">' for label, value, color in badges)
    bar = " |\n  ".join(f"{flag} <b>{title}</b>" if code == language else f'<a href="{file}">{flag} {title}</a>' for code, file, flag, title in LANGUAGES)
    structure = text.get("structure_own", facts["structure"])
    build = text.get("build_own", facts["build"])
    diagram = text.get("diagram_own", facts.get("diagram", ""))
    parts = [f'''<p align="center">
  <img src="images/ARMOR_BANNER.svg" alt="{name} banner" width="100%">
</p>

# {emoji} {name}

<p align="center">
  {bar}
</p>

### {text['tagline']}

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL%203.0-blue.svg" alt="GPL 3.0">
{badge_html}
</p>

---

{ui['honesty_prefix']}{text['honest']}

---

{glance(name, language, info, facts, text, ui)}{status_table(name, facts, text, ui)}## 🎯 {ui['overview']}
''']
    if text.get("intro"):
        parts.append(text["intro"] + "\n")
    parts.append("\n".join(f"* {item}" for item in text["bullets"]) + "\n")
    if shots.has(ROOT / name):
        parts.append(f"## 🖼️ {SHOTS_HEADING[language]}\n\n{shots.section(language, ROOT / name)}\n")
    if text.get("fit"):
        parts.append(f"## 🧩 {ui['fit']}\n\n{text['fit']}\n")
    if diagram:
        parts.append(f"## 🔄 {ui['architecture']}\n\n{diagram}\n")
    for section in text.get("sections", []):
        parts.append(f"## {section['icon']} {section['title']}\n\n" + "\n".join(f"* {item}" for item in section["bullets"]) + "\n")
    parts.append(f"## 📂 {ui['structure']}\n\n{structure}\n")
    requirements = text.get("requirements", facts.get("requirements"))   # worded in each language when text["requirements"] exists
    needs = f"**{ui['requirements']}:** " + ", ".join(requirements) + "\n\n" if requirements else ""
    parts.append(f"## 🛠️ {ui['dev']}\n\n{needs}{build}\n" + (f"\n{text['note']}\n" if text.get("note") else ""))

    def repo_url(repo: str) -> str:
        return f"https://github.com/{GITHUB_OWNER}/{repo}"

    related = "\n".join(
        f"* **[{other}]({repo_url(other)})** - {RELATED[language][other]}" if other != name else f"* **{other}** ({ui['here']}) - {RELATED[language][other]}"
        for other in ORDER)
    parts.append(f"## 🔗 {ui['related']}\n\n{ui['family']}\n\n{related}\n")
    matrix = "docs/CAPABILITY_MATRIX.md" if name == "ARMOR-DOCS" else f"{repo_url('ARMOR-DOCS')}/blob/main/docs/CAPABILITY_MATRIX.md"
    catalog = "docs/PROJECT_CATALOG.md" if name == "ARMOR-DOCS" else f"{repo_url('ARMOR-DOCS')}/blob/main/docs/PROJECT_CATALOG.md"
    parts.append(f"## 📚 {ui['community']}\n\n{ui['docs_intro']}\n\n"
                 f"* [{ui['doc_matrix']}]({matrix})\n* [{ui['doc_catalog']}]({catalog})\n"
                 f"* [{ui['doc_changelog']}](CHANGELOG.md)\n* [{ui['doc_license']}](LICENSE)\n* {ui['contact']}\n")
    parts.append(f"## 👤 {ui['author']}\n\n**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com\n\n## 📜 {ui['license']}\n\n{ui['license_text']}\n")
    return "\n".join(parts)


TREE_DRAWING = re.compile(r"^[ │]*[├└]──", re.M)


def literal_tree_problems(names=None) -> list[str]:
    """The sources whose Repository Structure holds a tree typed by hand: it must be `structure(lg, repo)`, which draws it from docs/structure.json of the repository."""
    problems: list[str] = []
    for name in (names if names is not None else ORDER):
        if (VERBATIM / name).is_dir():
            continue
        data = load(name)
        for code, *_ in LANGUAGES:
            text = data.TEXT[code]
            for key, value in (("structure_own", text.get("structure_own")), ("FACTS.structure", data.FACTS.get("structure")), ("body.structure", text.get("body", {}).get("structure"))):
                if value and TREE_DRAWING.search(value):
                    problems.append(f"{name}: the {code} source types the file tree by hand in {key} (write structure(lg, repo))")
    return problems


def outputs() -> dict[Path, str]:
    files: dict[Path, str] = {}
    for name in ORDER:
        for code, file, *_ in LANGUAGES:
            files[ROOT / name / file] = render(name, code)
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    stale = []
    problems = status_problems()
    if problems:
        print("Status tables incomplete:", *problems, sep="\n  ", file=sys.stderr)
        return 1
    problems = literal_tree_problems()
    if problems:
        print("The file tree is typed by hand in a source:", *problems, sep="\n  ", file=sys.stderr)
        return 1
    files = outputs()
    drifted = sorted(set(TYPED_PROBLEMS))
    if drifted:
        print("A figure typed in a README source is not the real one (write {{fact:NAME}} instead):", *drifted, sep=chr(10) + "  ", file=sys.stderr)
        return 1
    for path, content in files.items():
        current = path.read_text(encoding="utf-8").replace("\r\n", "\n") if path.exists() else None
        if current == content:
            continue
        stale.append(str(path))
        if not args.check:
            path.write_text(content, encoding="utf-8", newline="\n")
    if args.check and stale:
        print("READMEs out of date:", *stale, sep="\n  ", file=sys.stderr)
        return 1
    print("READMEs current" if args.check else f"READMEs written: {len(files)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
