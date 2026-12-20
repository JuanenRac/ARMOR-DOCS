#!/usr/bin/env python3
"""ARMOR-DOCS - what would leak if the repositories were published.

Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>. GPL-3.0-or-later.

    python tools/publication_check.py            # every ARMOR-* repository next to this one, tracked files and history
    python tools/publication_check.py ARMOR-NODE-RADAR --no-history
    python tools/publication_check.py ARMOR-STUDIO --ref=publicacion      # only the history that branch reaches (see clean_history.py)
    python tools/publication_check.py ARMOR-STUDIO --staged               # only what is staged for the next commit (what tools/install_hooks.sh runs before every commit)
    python tools/publication_check.py --json                              # the findings as one JSON document, for a CI step to read

It reads git only (tracked files, and with history every revision, commit authors and messages), never the ignored files, and it never
prints the matched secret: a finding shows the file, the line number and the kind, with the value cut to its first characters.

BLOCK  something that must not go public: a private key, a fleet secret or a broker password set in a build configuration or compiled into a firmware image, a public IP address, a personal e-mail address, a tracked secrets/ or .env
       file, a commit with a co-author or AI trailer, a commit author other than the project's.
REVIEW a line that looks like a literal password or token and needs a human look (test fixtures and documentation examples are common).

The exit status is 1 when anything is BLOCK, so a publication pipeline can refuse. Nothing here proves the absence of a secret.
"""
from __future__ import annotations

import ipaddress
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIXTURE_PATH = re.compile(r"(^|/)(tests?|conformance)/|(^|/)test_[^/]*$")
# The conformance vectors (conformance/*.json, *.tsv), the tool that writes them and the tests that read them carry sample keys on purpose
# ("literal token 0123456789ab..."): the allow list is these files AND these documented sample values (a counting sequence and a pattern of
# letters and digits). Any other value in the same file is still reported for a human look, and a private key, an address or a secret in a
# build setting still blocks there.
VECTOR_PATH = re.compile(r"(^|/)conformance/|(^|/)make_conformance\.py(:\d+)?$|(^|/)tests?/|(^|/)test_[^/]*$")
VECTOR_VALUE_PREFIXES = ("0123456789ab", "ab12cd34", "armor-diag-")
ALLOWED_AUTHOR = "JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>"   # the one clean_history.py gives the single commit it makes
ALLOWED_AUTHORS = {ALLOWED_AUTHOR, "Electro Hobby 3D <electrohobby3d@gmail.com>", "JuanenRac <electrohobby3d@gmail.com>"}   # both names of the same person are the project's own
# The committer a squash merge made on GitHub gets (the author stays the project's own), and the bots that open the pull requests of the family: an explicit list, never "any bot".
GITHUB_COMMITTER = "GitHub <noreply@github.com>"
KNOWN_BOTS = {"github-actions[bot] <41898282+github-actions[bot]@users.noreply.github.com>", "dependabot[bot] <49699333+dependabot[bot]@users.noreply.github.com>"}
ALLOWED_COMMITTERS = ALLOWED_AUTHORS | KNOWN_BOTS | {GITHUB_COMMITTER}
ALLOWED_AUTHORS = ALLOWED_AUTHORS | KNOWN_BOTS
# The tests of this repository's own checks (the publication check, the figures of the documents, the site) carry sample keys, addresses and e-mails on purpose, to prove that
# the checks refuse them: those files, in ARMOR-DOCS only, are not scanned for such samples. The same file name in another repository, or any other file here, is.
SELF_TEST_REPOSITORY = "ARMOR-DOCS"
SELF_TEST_FILES = re.compile(r"^tests/test_(publication_check|doc_facts|make_site|generator_edge_cases)\.py(:\d+)?$")
PUBLIC_EMAILS = {"electrohobby3d@gmail.com"}   # the project's own public address

PRIVATE_KEY = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")
EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@(?:gmail|hotmail|outlook|yahoo|icloud|proton(?:mail)?)\.[a-z]{2,}\b", re.I)
IPV4 = re.compile(r"(?<![\d.])(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})(?![\d.])")
LITERAL = re.compile(r"""(?ix)\b(pass(?:word|wd)?|secret|token|api[_-]?key|psk)\b["']?\s*[:=]\s*["']([^"'\s$`{}<>()]{8,})["']""")
# a build setting that carries a secret (CONFIG_ARMOR_FLEET_SECRET="...", CONFIG_ARMOR_MQTT_PASSWORD="...") with a value in it; an empty value is the public build
_SECRET_NAME = r"CONFIG_[A-Z0-9_]*(?:FLEET_SECRET|MQTT_PASSWORD|MQTT_PASS|WIFI_PASSWORD|_SECRET|_PASSWORD)[A-Z0-9_]*"
BUILD_SECRET = re.compile(_SECRET_NAME + r"""\s*=\s*"?([^"\s\0{}$<]{4,})""")   # a value with a space, a brace, a dollar or a bracket is a sentence or a template, not a secret
BUILD_SECRET_BYTES = re.compile(_SECRET_NAME.encode() + rb"""\s*=\s*"?([^"\s\0{}$<]{4,})""")
FIRMWARE_SUFFIXES = {".bin", ".elf", ".img", ".hex", ".uf2", ".apk", ".jar", ".zip", ".gz"}
BAD_PATH = re.compile(r"(^|/)(secrets/(?!.*example)|\.env$|.*\.env$|.*\.pem$|.*\.key$|id_[a-z0-9]+$)", re.I)
# the public registry of ports that ARMOR-COMMON generates: only comments and ARMOR_PORT_*=<number> lines, nothing a person could keep secret
PORTS_REGISTRY = "generated/armor-ports.env"
PORTS_LINE = re.compile(r"^(#.*|ARMOR_PORT_[A-Z0-9_]+=\d{1,5}|)$")
BINARY_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".ico", ".webp", ".pdf", ".zip", ".gz", ".bin", ".woff", ".woff2", ".ttf", ".jar", ".apk", ".stl", ".step", ".fcstd"}
# addresses that are public but say nothing about anyone: the well-known DNS resolvers and the boundary values that the private-address tests use
BENIGN_IPS = {
    "8.8.8.8", "8.8.4.4", "1.1.1.1", "1.0.0.1", "9.9.9.9", "1.2.3.4", "8.8.8.0", "8.0.0.1", "11.0.0.1",
    "172.15.0.1", "172.32.0.1", "192.169.0.1", "172.15.255.255", "172.32.0.0",
    # ARMOR-NETWORK's own private-range boundary tests and a parser fixture (a
    # fabricated DNS answer decoding to a real but unrelated public address,
    # not anyone's own infrastructure).
    "172.15.0.0", "1.0.0.0", "104.16.132.229",
    # ARMOR-NODE-SOLAR's inverter/BMS protocol fixtures: firmware version strings
    # ("Main Soft version : B69.12.0.0") that coincidentally parse as a
    # dotted-quad shape.
    "69.12.0.0", "68.8.0.0",
    # the inverter/BMS software version "B68.2.0.0" in ARMOR-COMMON, ARMOR-STUDIO and ARMOR-ANDROID-CONTROL fixtures, a browser version ("Chrome/120.0.0.0")
    # in the fixtures of ARMOR-SERVER, and a private-range boundary value of ARMOR-NETWORK's tests
    "68.2.0.0", "120.0.0.0", "131.0.0.0", "172.32.0.9",
}
# words that make a "literal" obviously not a secret
HARMLESS = re.compile(r"(?i)(example|placeholder|changeme|change-me|your[-_ ]|xxxx|\*{4}|test|fake|dummy|sample|correct-horse|adminpass|secret-for|0000|1111|aaaa|cccc|iiii|kkkk|oooo|\.\.\.)")


def git(repo: Path, *args: str, check: bool = True) -> str:
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if check and result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed in {repo.name}: {result.stderr.strip()[:200]}")
    return result.stdout


def is_conformance_vector(where: str, value: str) -> bool:
    """A value of the conformance vectors (or of the tool that writes them) is data of the contract, not a secret: it is one of the documented sample values and it sits in a vector file."""
    return bool(VECTOR_PATH.search(where)) and value.lower().startswith(VECTOR_VALUE_PREFIXES)


def public_ip(text: str) -> bool:
    try:
        address = ipaddress.ip_address(text)
    except ValueError:
        return False
    return address.is_global and not address.is_multicast and not text.startswith(("0.", "255."))


def scan_text(name: str, where: str, text: str, findings: list[tuple[str, str, str, str]]) -> None:
    if name == SELF_TEST_REPOSITORY and SELF_TEST_FILES.match(where):
        return
    for number, line in enumerate(text.splitlines(), 1):
        if len(line) > 2000:
            continue
        ref = f"{where}:{number}"
        if PRIVATE_KEY.search(line) and "abcdefghijklmnopqrstuvwxyz" not in line:   # a fake key body written in a test is not a key
            findings.append(("BLOCK", name, ref, "private key"))
        for match in EMAIL.finditer(line):
            if match.group(0).lower() in PUBLIC_EMAILS:
                continue
            findings.append(("BLOCK", name, ref, f"personal e-mail {match.group(0)[:4]}..."))
        for match in IPV4.finditer(line):
            candidate = match.group(1)
            if all(0 <= int(part) <= 255 for part in candidate.split(".")) and candidate not in BENIGN_IPS and public_ip(candidate) and not re.search(r"(?i)version|v\d+\.\d+\.\d+\.\d+|\d+\.\d+\.\d+\.\d+-", line[max(0, match.start() - 12):match.end() + 1]):
                findings.append(("BLOCK", name, ref, f"public IP address {candidate.split('.')[0]}.x.x.x"))
        for match in ([] if FIXTURE_PATH.search(where) else BUILD_SECRET.finditer(line)):   # a test that builds a configuration with a secret in it is the test of the refusal
            if not HARMLESS.search(match.group(1)) and len(set(match.group(1))) > 3:
                findings.append(("BLOCK", name, ref, "a secret is set in a build configuration"))
        for match in LITERAL.finditer(line):
            value = match.group(2)
            if not HARMLESS.search(value) and not HARMLESS.search(line) and len(set(value)) > 3:
                if is_conformance_vector(where, value):
                    continue
                findings.append(("REVIEW", name, ref, f"literal {match.group(1).lower()} {value[:3]}..."))


def scan_bytes(name: str, where: str, data: bytes, findings: list[tuple[str, str, str, str]]) -> None:
    """A firmware image or an archive with a build setting that carries a secret compiled or packed into it (the setting's name stays in the image's configuration block, with its value)."""
    for match in BUILD_SECRET_BYTES.finditer(data):
        value = match.group(1).decode("latin-1")
        if not HARMLESS.search(value) and len(set(value)) > 3:
            findings.append(("BLOCK", name, where, "a binary file carries a secret set in a build configuration"))
            return


def is_bad_path(path: str, content: bytes | None = None) -> bool:
    """BAD_PATH, except the one file that is the generated port registry and whose lines are only comments or ARMOR_PORT_*=<integer>."""
    if not BAD_PATH.search(path):
        return False
    if path == PORTS_REGISTRY and content is not None:
        lines = content.decode("utf-8", errors="replace").replace("\r", "").split("\n")
        return not all(PORTS_LINE.match(line.strip()) for line in lines)
    return True


def check_staged(repo: Path) -> list[tuple[str, str, str, str]]:
    """What is staged for the next commit: the paths and the content of the staged files, never the history."""
    name = repo.name
    findings: list[tuple[str, str, str, str]] = []
    for path in [p for p in git(repo, "diff", "--cached", "--name-only", "--diff-filter=ACMR").splitlines() if p]:
        shown = subprocess.run(["git", "-C", str(repo), "show", f":{path}"], capture_output=True)
        if is_bad_path(path, shown.stdout if shown.returncode == 0 else None):
            findings.append(("BLOCK", name, path, "a secrets, key or environment file is staged"))
        if shown.returncode != 0:
            continue
        suffix = Path(path).suffix.lower()
        if suffix in FIRMWARE_SUFFIXES:
            scan_bytes(name, path, shown.stdout, findings)
        elif suffix not in BINARY_SUFFIXES:
            scan_text(name, path, shown.stdout.decode("utf-8", errors="replace"), findings)
    return findings


def check_repo(repo: Path, history: bool, ref: str | None = None) -> list[tuple[str, str, str, str]]:
    name = repo.name
    findings: list[tuple[str, str, str, str]] = []
    tracked = [path for path in git(repo, "ls-files").splitlines() if path]
    for path in tracked:
        try:
            tracked_bytes = (repo / path).read_bytes() if path == PORTS_REGISTRY else None
        except OSError:
            tracked_bytes = None
        if is_bad_path(path, tracked_bytes):
            findings.append(("BLOCK", name, path, "a secrets, key or environment file is tracked"))
        if Path(path).suffix.lower() in FIRMWARE_SUFFIXES:
            try:
                scan_bytes(name, path, (repo / path).read_bytes(), findings)
            except OSError:
                pass
        if Path(path).suffix.lower() in BINARY_SUFFIXES:
            continue
        try:
            text = (repo / path).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        scan_text(name, path, text, findings)
    log = git(repo, "log", ref or "--all", "--format=%H%x1f%an <%ae>%x1f%cn <%ce>%x1f%B%x1e")
    for record in [r for r in log.split("\x1e") if r.strip()]:
        parts = record.strip("\n").split("\x1f", 3)
        if len(parts) < 4:
            continue
        sha, author, committer, message = parts[0][:10], parts[1], parts[2], parts[3]
        if author not in ALLOWED_AUTHORS or committer not in ALLOWED_COMMITTERS:
            findings.append(("BLOCK", name, f"commit {sha}", f"author or committer is not the project's ({author.split('<')[0].strip()})"))
        if re.search(r"(?im)^(co-authored-by|generated with|signed-off-by)\b", message) or "claude" in message.lower():
            findings.append(("BLOCK", name, f"commit {sha}", "the message has a co-author, AI or sign-off trailer"))
    if history:
        seen: set[tuple[str, str]] = set()
        revisions = git(repo, "rev-list", ref or "--all").split()
        for revision in revisions:
            names = git(repo, "ls-tree", "-r", "--name-only", revision).splitlines()
            for path in names:
                if BAD_PATH.search(path) and ("path", path) not in seen and (path != PORTS_REGISTRY or is_bad_path(path, git(repo, "show", f"{revision}:{path}", check=False).encode())):
                    seen.add(("path", path))
                    findings.append(("BLOCK", name, f"{path} @ {revision[:10]}", "a secrets, key or environment file was tracked in the history"))
        # removed lines only: what was once committed and later taken out is still public
        diff = git(repo, "log", ref or "--all", "-p", "--no-color", "-M", "--diff-filter=MDR", "--unified=0", "--format=commit %h", check=False)
        current = ""
        current_path = ""
        for line in diff.splitlines():
            if line.startswith("commit "):
                current = line[7:]
            elif line.startswith("--- "):
                current_path = line[4:].removeprefix("a/")
            elif line.startswith("-") and not line.startswith("---"):
                extra: list[tuple[str, str, str, str]] = []
                scan_text(name, f"history {current}", line[1:], extra)
                for item in extra:
                    # An address written in a test or a conformance fixture is there to be "outside the house" (8.8.8.8, 1.1.1.1...): it is data of the test, not of anybody's network.
                    if item[3].startswith("public IP address") and FIXTURE_PATH.search(current_path):
                        continue
                    key = (item[2], item[3])
                    if key not in seen:
                        seen.add(key)
                        findings.append((item[0], item[1], item[2].rsplit(":", 1)[0] + " (a removed line)", item[3]))
    return findings


def main(argv: list[str]) -> int:
    history = "--no-history" not in argv
    staged = "--staged" in argv
    as_json = "--json" in argv
    ref = next((a.split("=", 1)[1] for a in argv if a.startswith("--ref=")), None)
    names = [a for a in argv if not a.startswith("--")]
    repos = [ROOT / n for n in names] if names else sorted(p for p in ROOT.glob("ARMOR-*") if (p / ".git").exists())
    blocked = 0
    report: list[dict[str, object]] = []
    for repo in repos:
        findings = check_staged(repo) if staged else check_repo(repo, history, ref)
        block = [f for f in findings if f[0] == "BLOCK"]
        review = [f for f in findings if f[0] == "REVIEW"]
        blocked += len(block)
        report.append({"repository": repo.name, "block": len(block), "review": len(review), "findings": [{"level": k, "where": w, "what": what} for k, _n, w, what in findings]})
        if as_json:
            continue
        print(f"{repo.name:24} BLOCK {len(block):3}  REVIEW {len(review):3}")
        for kind, _name, where, what in findings[:60]:
            print(f"   {kind:6} {where}  {what}")
        if len(findings) > 60:
            print(f"   ... and {len(findings) - 60} more")
    if as_json:
        print(json.dumps({"result": "FAIL" if blocked else "PASS", "repositories": report}, indent=2))
    else:
        print("PUBLICATION_CHECK=" + ("FAIL" if blocked else "PASS"))
    return 1 if blocked else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
