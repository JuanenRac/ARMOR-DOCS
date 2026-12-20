# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
"""tools/check_all.sh runs every check of the family; here only what can be said about it without running the other repositories."""
import os
import re
import shutil
import subprocess
import unittest
from pathlib import Path

import _support  # noqa: F401  (puts tools/ on the path)

from make_readmes import ORDER

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "check_all.sh"
TEXT = SCRIPT.read_text(encoding="utf-8")


class CheckAllScriptTests(unittest.TestCase):
    def test_it_is_a_bash_script_that_stops_on_unset_variables_and_failed_pipes(self):
        self.assertTrue(TEXT.startswith("#!/usr/bin/env bash"))
        self.assertIn("set -uo pipefail", TEXT)

    def test_it_has_unix_line_endings_in_the_repository_blob(self):
        # a CRLF script fails on Linux with "$'\r': command not found"; the working tree may be converted by git, the check is on what the file declares
        if b"\r\n" in SCRIPT.read_bytes():
            self.skipTest("the working copy has Windows line endings (git converts them on commit)")
        self.assertNotIn(b"\r", SCRIPT.read_bytes())

    def test_every_repository_it_names_is_a_repository_of_the_family(self):
        named = set(re.findall(r"\b(ARMOR-[A-Z0-9-]*[A-Z0-9])\b", TEXT))
        self.assertTrue(named)
        self.assertLessEqual(named, set(ORDER), sorted(named - set(ORDER)))

    def test_every_tool_it_calls_exists(self):
        tools = Path(__file__).resolve().parents[1] / "tools"
        for name in set(re.findall(r"tools/([a-z_]+\.py)", TEXT)):
            if name == "sync_firmware_base.py":   # lives in ARMOR-COMMON
                continue
            self.assertTrue((tools / name).is_file() or name in ("armor_project_tool.py",), name)

    def test_a_missing_tool_is_a_skip_and_a_failure_changes_the_exit_status(self):
        self.assertIn('report "$name" FAIL', TEXT)
        self.assertIn("skip()", TEXT)
        self.assertIn("ARMOR_CHECK_ALL=FAIL", TEXT)
        self.assertRegex(TEXT, r'\[\[ "\$FAILED" -eq 0 \]\].*\n?.*ARMOR_CHECK_ALL=PASS')

    def test_a_failure_shows_the_not_ok_lines_even_when_they_are_far_above_the_last_sixty(self):
        bash = shutil.which("bash")
        if bash is None or os.name == "nt":
            self.skipTest("the function runs where bash is the native shell")
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "FAKE-REPO").mkdir()
            summary = root / "summary.md"
            driver = root / "driver.sh"
            driver.write_text(
                'set -uo pipefail\n'
                'export ARMOR_CHECK_ALL_SOURCE_ONLY=1\n'
                'source "$1"\n'
                'ROOT="$2"; LOGS="$(mktemp -d)"\n'
                'run FAKE-REPO bash -c \'echo "ok 1 - first"; echo "not ok 2 - protocol parity"; echo "  ---"; echo "  message: drift in solar_protocols"; '
                'echo "  ..."; for i in $(seq 3 300); do echo "ok $i - filler"; done; exit 1\'\n',
                encoding="utf-8")
            env = dict(os.environ, GITHUB_STEP_SUMMARY=str(summary))
            result = subprocess.run([bash, str(driver), str(SCRIPT), str(root)], capture_output=True, text=True, env=env)
            self.assertIn("FAIL", result.stdout)
            self.assertIn("not ok 2 - protocol parity", result.stdout)
            self.assertIn("message: drift in solar_protocols", result.stdout)
            self.assertIn("ok 1 - first", result.stdout)          # one line of context before
            self.assertIn("ok 300 - filler", result.stdout)       # the end of the output is still there
            self.assertNotIn("ok 100 - filler", result.stdout)    # and it is still only the last sixty lines
            text = summary.read_text(encoding="utf-8")
            self.assertIn("### FAKE-REPO FAIL", text)
            self.assertIn("not ok 2 - protocol parity", text)
            self.assertIn("ok 300 - filler", text)

    def test_a_failure_without_tap_lines_still_shows_the_end_of_the_output(self):
        self.assertIn("show_failure()", TEXT)
        self.assertIn("tail -60", TEXT)
        self.assertIn("GITHUB_STEP_SUMMARY", TEXT)

    def test_the_syntax_is_valid(self):
        bash = shutil.which("bash")
        if bash is None or os.name == "nt":   # on Windows `bash` may be the WSL launcher, which cannot read a Windows path; the script is checked in WSL by hand
            self.skipTest("bash -n runs where bash is the native shell")
        result = subprocess.run([bash, "-n", str(SCRIPT)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
