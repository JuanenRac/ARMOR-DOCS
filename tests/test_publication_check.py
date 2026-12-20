# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
import contextlib
import io
import os
import subprocess
import unittest
from unittest import mock

import _support  # noqa: F401  (puts tools/ on the path)
from _support import TempRepo

import publication_check as check


def scan(text, where="file.txt"):
    findings = []
    check.scan_text("REPO", where, text, findings)
    return findings


class ScanTextTests(unittest.TestCase):
    def test_private_key_header_blocks(self):
        findings = scan("-----BEGIN OPENSSH PRIVATE KEY-----")
        self.assertEqual([f[0] for f in findings], ["BLOCK"])
        self.assertIn("private key", findings[0][3])
        self.assertEqual(findings[0][2], "file.txt:1")

    def test_public_certificate_header_is_not_a_private_key(self):
        self.assertEqual(scan("-----BEGIN CERTIFICATE-----"), [])

    def test_personal_email_blocks_but_the_projects_own_does_not(self):
        findings = scan("write to somebody.private@gmail.com")
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0][0], "BLOCK")
        self.assertNotIn("somebody.private", findings[0][3])   # the address itself is never printed in full
        self.assertEqual(scan("contact electrohobby3d@gmail.com"), [])
        self.assertEqual(scan("contact ELECTROHOBBY3D@GMAIL.COM"), [])

    def test_other_domains_are_not_personal_email(self):
        self.assertEqual(scan("mail user@example.org"), [])

    def test_public_ip_blocks_and_never_prints_the_whole_address(self):
        findings = scan("server at 93.184.216.34")
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0][0], "BLOCK")
        self.assertIn("93.x.x.x", findings[0][3])
        self.assertNotIn("184", findings[0][3])

    def test_private_loopback_and_benign_addresses_pass(self):
        for text in ("192.168.0.180", "10.0.0.1", "127.0.0.1", "172.16.5.5", "169.254.1.1", "224.0.0.1", "8.8.8.8", "1.1.1.1"):
            self.assertEqual(scan(f"host {text}"), [], text)

    def test_version_numbers_that_look_like_addresses_pass(self):
        self.assertEqual(scan("firmware version 93.184.216.34"), [])
        self.assertEqual(scan("tag v93.184.216.34"), [])
        self.assertEqual(scan("build 93.184.216.34-rc1"), [])

    def test_out_of_range_octets_are_not_addresses(self):
        self.assertEqual(scan("value 999.184.216.34"), [])

    def test_public_ip_helper(self):
        self.assertTrue(check.public_ip("93.184.216.34"))
        self.assertFalse(check.public_ip("192.168.1.1"))
        self.assertFalse(check.public_ip("not an address"))
        self.assertFalse(check.public_ip("0.1.2.3"))
        self.assertFalse(check.public_ip("255.255.255.255"))

    def test_literal_password_goes_to_review(self):
        findings = scan('password = "Zx9qLmN42pT"')
        self.assertEqual([f[0] for f in findings], ["REVIEW"])
        self.assertIn("zx9", findings[0][3].lower())
        self.assertNotIn("Zx9qLmN42pT", findings[0][3])   # cut to the first characters

    def test_literal_variants(self):
        self.assertEqual(len(scan('"api_key": "Qw8rTy2uIo5p"')), 1)
        self.assertEqual(len(scan("token: 'Abcd1234Efgh'")), 1)
        self.assertEqual(len(scan('PSK="Mn73kLq92Ws"')), 1)

    def test_harmless_literals_are_ignored(self):
        for text in ('password = "changeme-please"', 'secret = "example-secret-value"', 'token = "fake-token-value"',
                     'password = "$ENV_PASSWORD_VALUE"', 'password = "short"', 'password = "aaaaaaaaaaaa"', 'password = "abababababab"'):
            self.assertEqual(scan(text), [], text)

    def test_harmless_word_on_the_line_clears_a_literal(self):
        self.assertEqual(scan('# test fixture: password = "Zx9qLmN42pT"'), [])

    def test_very_long_lines_are_skipped(self):
        self.assertEqual(scan("-----BEGIN PRIVATE KEY-----" + "x" * 2100), [])

    def test_line_numbers_are_reported(self):
        findings = scan("ok\nok\n-----BEGIN RSA PRIVATE KEY-----\n", where="a/b.pem")
        self.assertEqual(findings[0][2], "a/b.pem:3")

    def test_bad_path_patterns(self):
        for path in ("secrets/mqtt.txt", "a/b/secrets/token", ".env", "deploy/prod.env", "certs/server.pem", "certs/server.key", "id_ed25519", "x/id_rsa"):
            self.assertTrue(check.BAD_PATH.search(path), path)
        for path in ("secrets/example.txt", "docs/environment.md", "src/key_value.py", "README.md", "id_.txt"):
            self.assertFalse(check.BAD_PATH.search(path), path)

    def test_fixture_path_pattern(self):
        for path in ("tests/test_a.py", "src/tests/x.py", "conformance/a.json", "test_thing.py", "tools/test_thing.py"):
            self.assertTrue(check.FIXTURE_PATH.search(path), path)
        self.assertFalse(check.FIXTURE_PATH.search("src/contest/a.py"))


class PortRegistryTests(unittest.TestCase):
    GENERATED = b"# Generated from the contract. Do not edit.\nARMOR_PORT_SERVER=18080\nARMOR_PORT_MQTT=1883\n\n"

    def test_the_generated_registry_of_ports_passes(self):
        self.assertFalse(check.is_bad_path("generated/armor-ports.env", self.GENERATED))

    def test_the_registry_with_another_key_or_a_secret_still_blocks(self):
        self.assertTrue(check.is_bad_path("generated/armor-ports.env", self.GENERATED + b"ARMOR_API_TOKEN=abc\n"))
        self.assertTrue(check.is_bad_path("generated/armor-ports.env", self.GENERATED + b"ARMOR_PORT_SERVER=http\n"))
        self.assertTrue(check.is_bad_path("generated/armor-ports.env", None))

    def test_any_other_env_file_blocks_even_with_the_same_content(self):
        self.assertTrue(check.is_bad_path("other/armor-ports.env", self.GENERATED))
        self.assertTrue(check.is_bad_path(".env", self.GENERATED))
        self.assertTrue(check.is_bad_path("generated/other.env", self.GENERATED))


class SelfTestFileTests(unittest.TestCase):
    """The tests of the checks of ARMOR-DOCS carry samples on purpose; nothing else is let through."""

    def scan_in(self, repository, where):
        findings = []
        check.scan_text(repository, where, "KEY = '-----BEGIN PRIVATE KEY-----'\nIP = '93.184.216.34'\nMAIL = 'someone@gmail.com'\n", findings)
        return findings

    def test_the_samples_of_the_own_tests_of_the_checks_are_not_findings(self):
        for name in ("test_publication_check.py", "test_doc_facts.py", "test_make_site.py"):
            self.assertEqual(self.scan_in("ARMOR-DOCS", "tests/" + name), [], name)

    def test_any_other_file_of_the_repository_still_blocks(self):
        self.assertEqual(len(self.scan_in("ARMOR-DOCS", "tests/test_other.py")), 3)
        self.assertEqual(len(self.scan_in("ARMOR-DOCS", "tools/publication_check.py")), 3)

    def test_the_same_file_name_in_another_repository_still_blocks(self):
        self.assertEqual(len(self.scan_in("ARMOR-COMMON", "tests/test_publication_check.py")), 3)


class ConformanceVectorTests(unittest.TestCase):
    SAMPLE = '"token": "0123456789abcdef0123456789abcdef"'

    def test_the_documented_sample_values_of_the_vectors_are_allowed(self):
        for where in ("conformance/node_control_command.json", "conformance/wire_cases.tsv", "tools/make_conformance.py", "tests/test_contracts.py"):
            self.assertEqual(scan(self.SAMPLE, where), [], where)
        self.assertEqual(scan('"token": "AB12CD34EF56AB12"', "conformance/electrical_command.json"), [])
        self.assertEqual(scan('"token": "ab12cd34ef56ab12"', "conformance/electrical_result.json"), [])

    def test_the_same_value_outside_the_vector_files_is_still_reviewed(self):
        self.assertEqual([f[0] for f in scan(self.SAMPLE, "src/config.py")], ["REVIEW"])

    def test_another_value_in_a_vector_file_is_still_reviewed(self):
        self.assertEqual([f[0] for f in scan('"token": "Zk3q9Xw7Lm2Pv8Rt"', "conformance/node_control_command.json")], ["REVIEW"])

    def test_real_secrets_still_block_in_a_vector_file(self):
        self.assertEqual([f[0] for f in scan("-----BEGIN RSA PRIVATE KEY-----", "conformance/a.json")], ["BLOCK"])
        self.assertEqual([f[0] for f in scan("server at 93.184.216.34", "conformance/a.json")], ["BLOCK"])
        self.assertEqual([f[0] for f in scan("write to somebody.private@gmail.com", "conformance/a.json")], ["BLOCK"])


class CheckRepoTests(unittest.TestCase):
    def test_clean_repository_has_no_findings(self):
        with TempRepo() as repo:
            repo.write("README.md", "# Hello\nNothing to see.\n")
            repo.commit("Add readme")
            self.assertEqual(check.check_repo(repo.path, history=True), [])

    def test_tracked_env_and_key_files_block(self):
        with TempRepo() as repo:
            repo.write(".env", "A=1\n")
            repo.write("certs/server.key", "data\n")
            repo.write("secrets/example.txt", "ok\n")
            repo.commit()
            findings = check.check_repo(repo.path, history=False)
            paths = sorted(f[2] for f in findings if f[0] == "BLOCK")
            self.assertEqual(paths, [".env", "certs/server.key"])

    def test_binary_files_are_not_scanned(self):
        with TempRepo() as repo:
            repo.write("logo.png", "-----BEGIN PRIVATE KEY-----\n")
            repo.commit()
            self.assertEqual(check.check_repo(repo.path, history=False), [])

    def test_undecodable_files_are_skipped(self):
        with TempRepo() as repo:
            (repo.path / "blob.dat").write_bytes(b"\xff\xfe\x00-----BEGIN PRIVATE KEY-----")
            repo.commit()
            self.assertEqual(check.check_repo(repo.path, history=False), [])

    def test_foreign_author_blocks(self):
        with TempRepo() as repo:
            repo.write("a.txt", "x\n")
            repo.commit("Add", name="Somebody Else", email="else@example.org")
            findings = check.check_repo(repo.path, history=False)
            self.assertEqual(len(findings), 1)
            self.assertIn("author or committer", findings[0][3])
            self.assertTrue(findings[0][2].startswith("commit "))

    def test_both_names_of_the_owner_are_allowed(self):
        with TempRepo() as repo:
            repo.write("a.txt", "x\n")
            repo.commit("Add", name="Electro Hobby 3D", email="electrohobby3d@gmail.com")
            self.assertEqual(check.check_repo(repo.path, history=False), [])

    def commit_as(self, repo, author, committer):
        repo.write("a.txt", "x\n")
        repo.git("add", "-A")
        env = dict(os.environ, GIT_AUTHOR_NAME=author[0], GIT_AUTHOR_EMAIL=author[1], GIT_COMMITTER_NAME=committer[0], GIT_COMMITTER_EMAIL=committer[1])
        subprocess.run(["git", "-C", str(repo.path), "commit", "-q", "-m", "Add"], check=True, env=env, capture_output=True)

    def test_the_committer_of_a_squash_merge_on_github_is_allowed_with_the_projects_author(self):
        with TempRepo() as repo:
            self.commit_as(repo, ("Electro Hobby 3D", "electrohobby3d@gmail.com"), ("GitHub", "noreply@github.com"))
            self.assertEqual(check.check_repo(repo.path, history=False), [])

    def test_a_foreign_author_is_refused_even_when_github_committed_it(self):
        with TempRepo() as repo:
            self.commit_as(repo, ("Somebody Else", "else@example.org"), ("GitHub", "noreply@github.com"))
            self.assertEqual(len(check.check_repo(repo.path, history=False)), 1)

    def test_the_listed_bots_are_allowed_and_another_bot_is_not(self):
        with TempRepo() as repo:
            bot = ("github-actions[bot]", "41898282+github-actions[bot]@users.noreply.github.com")
            self.commit_as(repo, bot, bot)
            self.assertEqual(check.check_repo(repo.path, history=False), [])
        with TempRepo() as repo:
            other = ("some-app[bot]", "1+some-app[bot]@users.noreply.github.com")
            self.commit_as(repo, other, other)
            self.assertEqual(len(check.check_repo(repo.path, history=False)), 1)

    def test_trailers_and_ai_mentions_in_commit_messages_block(self):
        for message in ("Fix\n\nCo-Authored-By: Someone <a@b.c>", "Fix\n\nGenerated with a tool", "Fix\n\nSigned-off-by: X", "Ask " + "Cla" + "ude about it"):   # the word the check refuses, written in two pieces so that this file does not carry it
            with TempRepo() as repo:
                repo.write("a.txt", "x\n")
                repo.commit(message)
                findings = check.check_repo(repo.path, history=False)
                self.assertEqual(len(findings), 1, message)
                self.assertIn("trailer", findings[0][3])

    def test_a_secret_removed_later_is_still_found_in_history(self):
        with TempRepo() as repo:
            repo.write("config.txt", "key line\nhost 93.184.216.34\n")
            repo.commit("Add config")
            repo.write("config.txt", "key line\n")
            repo.commit("Remove address")
            self.assertEqual(check.check_repo(repo.path, history=False), [])
            findings = check.check_repo(repo.path, history=True)
            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0][0], "BLOCK")
            self.assertIn("a removed line", findings[0][2])
            self.assertIn("public IP", findings[0][3])

    def test_a_removed_address_in_a_test_fixture_is_not_a_finding(self):
        with TempRepo() as repo:
            repo.write("tests/test_a.py", "ADDR = '93.184.216.34'\n")
            repo.commit("Add test")
            repo.write("tests/test_a.py", "ADDR = None\n")
            repo.commit("Edit test")
            self.assertEqual(check.check_repo(repo.path, history=True), [])

    def test_a_key_file_deleted_later_is_found_in_history(self):
        with TempRepo() as repo:
            repo.write("deploy/server.pem", "data\n")
            repo.commit("Add")
            repo.git("rm", "-q", "deploy/server.pem")
            repo.commit("Remove")
            self.assertEqual(check.check_repo(repo.path, history=False), [])
            findings = check.check_repo(repo.path, history=True)
            self.assertTrue(any("tracked in the history" in f[3] for f in findings))

    def test_ref_limits_the_commits_that_are_read(self):
        with TempRepo() as repo:
            repo.write("a.txt", "x\n")
            repo.commit("Add")
            repo.git("branch", "clean")
            repo.write("b.txt", "y\n")
            repo.commit("Add b", name="Somebody Else", email="else@example.org")
            self.assertEqual(check.check_repo(repo.path, history=False, ref="clean"), [])
            self.assertEqual(len(check.check_repo(repo.path, history=False)), 1)

    def test_git_failure_raises(self):
        with TempRepo() as repo:
            with self.assertRaises(RuntimeError):
                check.git(repo.path, "no-such-command")


class MainTests(unittest.TestCase):
    def run_main(self, argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = check.main(argv)
        return code, out.getvalue()

    def test_pass_and_fail_exit_codes(self):
        with TempRepo("ARMOR-CLEAN") as clean, TempRepo("ARMOR-DIRTY") as dirty:
            clean.write("a.txt", "x\n")
            clean.commit()
            dirty.write(".env", "A=1\n")
            dirty.commit()
            with mock.patch.object(check, "ROOT", clean.path.parent):
                code, out = self.run_main(["ARMOR-CLEAN", "--no-history"])
                self.assertEqual(code, 0)
                self.assertIn("PUBLICATION_CHECK=PASS", out)
            with mock.patch.object(check, "ROOT", dirty.path.parent):
                code, out = self.run_main(["ARMOR-DIRTY", "--no-history"])
                self.assertEqual(code, 1)
                self.assertIn("PUBLICATION_CHECK=FAIL", out)
                self.assertIn("BLOCK", out)

    def test_review_findings_do_not_fail_the_run(self):
        with TempRepo("ARMOR-REVIEW") as repo:
            repo.write("config.py", 'password = "Zx9qLmN42pT"\n')
            repo.commit()
            with mock.patch.object(check, "ROOT", repo.path.parent):
                code, out = self.run_main(["ARMOR-REVIEW", "--no-history"])
            self.assertEqual(code, 0)
            self.assertIn("REVIEW", out)
            self.assertNotIn("Zx9qLmN42pT", out)

    def test_without_names_every_git_repository_next_to_it_is_checked(self):
        with TempRepo("ARMOR-ONE") as repo:
            repo.write("a.txt", "x\n")
            repo.commit()
            (repo.path.parent / "ARMOR-NOGIT").mkdir()
            with mock.patch.object(check, "ROOT", repo.path.parent):
                code, out = self.run_main(["--no-history"])
            self.assertEqual(code, 0)
            self.assertIn("ARMOR-ONE", out)
            self.assertNotIn("ARMOR-NOGIT", out)

    def test_ref_option_is_passed_through(self):
        with TempRepo("ARMOR-REF") as repo:
            repo.write("a.txt", "x\n")
            repo.commit()
            with mock.patch.object(check, "ROOT", repo.path.parent):
                code, _out = self.run_main(["ARMOR-REF", "--ref=main"])
            self.assertEqual(code, 0)

    def test_long_reports_are_cut(self):
        with TempRepo("ARMOR-MANY") as repo:
            for index in range(70):
                repo.write(f"secrets/token{index}.txt", "x\n")
            repo.commit()
            with mock.patch.object(check, "ROOT", repo.path.parent):
                code, out = self.run_main(["ARMOR-MANY", "--no-history"])
            self.assertEqual(code, 1)
            self.assertIn("and 10 more", out)


class BuildSecretTests(unittest.TestCase):
    """A fleet secret or a broker password set in a build configuration, in a text file or inside a firmware image, is a leak; an empty value is the public build."""

    def test_a_secret_in_a_configuration_blocks_and_is_never_printed(self):
        findings = scan('CONFIG_ARMOR_FLEET_SECRET="0123456789abcdef"\n', "secrets/generic.conf")
        self.assertEqual([f[0] for f in findings], ["BLOCK"])
        self.assertNotIn("0123456789", findings[0][3])

    def test_an_empty_value_a_template_and_a_sentence_are_not_secrets(self):
        for text in ('CONFIG_ARMOR_FLEET_SECRET=""', 'CONFIG_ARMOR_MQTT_PASSWORD="{password}"', 'CONFIG_ARMOR_MQTT_PASSWORD="the password printed once"', "CONFIG_ARMOR_MQTT_PASSWORD=$PASSWORD"):
            self.assertEqual(scan(text, "secrets/node.conf.example"), [], text)

    def test_a_test_that_builds_such_a_configuration_is_not_a_finding(self):
        self.assertEqual(scan('CONFIG_ARMOR_FLEET_SECRET="0123456789abcdef"', "tests/test_release.py"), [])

    def test_a_tracked_firmware_image_with_the_secret_inside_blocks(self):
        with TempRepo() as repo:
            (repo.path / "node.bin").write_bytes(b'\x00\x01CONFIG_ARMOR_FLEET_SECRET="Xq7LmP4rTz91"\x00\x02')
            (repo.path / "clean.bin").write_bytes(b'\x00\x01CONFIG_ARMOR_FLEET_SECRET=""\x00\x02')
            repo.commit()
            findings = check.check_repo(repo.path, history=False)
        self.assertEqual([(f[0], f[2]) for f in findings], [("BLOCK", "node.bin")])
        self.assertNotIn("Xq7LmP4rTz91", findings[0][3])


class StagedAndJsonTests(unittest.TestCase):
    def test_only_what_is_staged_is_read(self):
        with TempRepo() as repo:
            repo.write("a.txt", "fine\n")
            repo.commit()
            repo.write("b.txt", "write to somebody.private@gmail.com\n")
            repo.write("certs/server.key", "data\n")
            repo.git("add", "b.txt", "certs/server.key")
            repo.write("c.txt", "write to other.private@gmail.com\n")   # not staged: not read
            findings = check.check_staged(repo.path)
        self.assertEqual(sorted((f[0], f[2]) for f in findings), [("BLOCK", "b.txt:1"), ("BLOCK", "certs/server.key")])

    def test_nothing_staged_is_clean(self):
        with TempRepo() as repo:
            repo.write("a.txt", "fine\n")
            repo.commit()
            self.assertEqual(check.check_staged(repo.path), [])

    def test_a_staged_image_with_a_secret_blocks(self):
        with TempRepo() as repo:
            (repo.path / "node.bin").write_bytes(b'CONFIG_ARMOR_MQTT_PASSWORD="Xq7LmP4rTz91"\x00')
            repo.git("add", "node.bin")
            self.assertEqual([f[0] for f in check.check_staged(repo.path)], ["BLOCK"])

    def test_json_output_is_one_document(self):
        import json
        with TempRepo("ARMOR-JSON") as repo:
            repo.write(".env", "A=1\n")
            repo.commit()
            out = io.StringIO()
            with mock.patch.object(check, "ROOT", repo.path.parent), contextlib.redirect_stdout(out):
                code = check.main(["ARMOR-JSON", "--no-history", "--json"])
        document = json.loads(out.getvalue())
        self.assertEqual(code, 1)
        self.assertEqual(document["result"], "FAIL")
        self.assertEqual(document["repositories"][0]["block"], 1)
        self.assertEqual(document["repositories"][0]["findings"][0]["where"], ".env")


if __name__ == "__main__":
    unittest.main()
