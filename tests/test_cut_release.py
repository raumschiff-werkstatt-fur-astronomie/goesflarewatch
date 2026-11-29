"""A program release is one year-and-month entry, and it excludes the external library."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CUT = ROOT / "tools" / "cut_release.py"
CATALOG = ROOT / "tools"


def run_cut(args):
    return subprocess.run(
        [sys.executable, str(CUT), *args],
        capture_output=True,
        text=True,
    )


def write_program(source, version, setup=True):
    source = Path(source)
    source.mkdir(parents=True, exist_ok=True)
    (source / "version.py").write_text('VERSION = "%s"\n' % version, encoding="utf-8")
    if setup:
        (source / "wifi_setup.py").write_text("# setup\n", encoding="utf-8")
        import_line = "from wifi_setup import WifiSetup\n"
    else:
        import_line = "from wifi_manager import WifiManager\n"
    (source / "solar_flare_alert.py").write_text(import_line + "VERSION = %r\n" % version, encoding="utf-8")
    (source / "wifi_manager.py").write_text("# external\n", encoding="utf-8")


def write_catalog(catalog):
    catalog = Path(catalog)
    (catalog / "versions").mkdir(parents=True)
    (catalog / "versions" / "2025.03").mkdir()
    (catalog / "versions" / "2025.03" / "version.py").write_text(
        'VERSION = "2025.03"\n', encoding="utf-8"
    )
    entry = {
        "version": "2025.03",
        "date": "2025-03",
        "latest": True,
        "files": [{"name": "version.py", "file": "versions/2025.03/version.py"}],
        "notes": {"en": "Older.", "de": "Älter."},
    }
    (catalog / "versions.json").write_text(json.dumps([entry]), encoding="utf-8")


class CutReleaseTest(unittest.TestCase):
    def test_a_new_month_becomes_the_only_latest_release(self):
        with tempfile.TemporaryDirectory() as source, tempfile.TemporaryDirectory() as catalog:
            write_program(source, "2027.01")
            write_catalog(catalog)
            result = run_cut(
                [
                    "2027.01",
                    "--note-en",
                    "The lamp keeps the password.",
                    "--note-de",
                    "Die Lampe behält das Passwort.",
                    "--source",
                    source,
                    "--catalog",
                    catalog,
                ]
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            frozen = Path(catalog) / "versions" / "2027.01"
            self.assertTrue((frozen / "wifi_setup.py").is_file())
            self.assertFalse((frozen / "wifi_manager.py").exists())
            data = json.loads((Path(catalog) / "versions.json").read_text(encoding="utf-8"))
            latest = [item for item in data if item.get("latest") is True]
            self.assertEqual([item["version"] for item in latest], ["2027.01"])
            self.assertEqual(latest[0]["files"][0]["name"], "wifi_setup.py")
            self.assertIn("Ä", result.stdout + (Path(catalog) / "versions.json").read_text(encoding="utf-8"))

    def test_the_same_month_cannot_be_frozen_twice(self):
        with tempfile.TemporaryDirectory() as source, tempfile.TemporaryDirectory() as catalog:
            write_program(source, "2027.01")
            write_catalog(catalog)
            args = [
                "2027.01",
                "--note-en",
                "One.",
                "--note-de",
                "Eins.",
                "--source",
                source,
                "--catalog",
                catalog,
            ]
            first = run_cut(args)
            self.assertEqual(first.returncode, 0, first.stderr)
            second = run_cut(args)
            self.assertNotEqual(second.returncode, 0)
            self.assertIn("already", second.stderr + second.stdout)

    def test_the_recorded_version_must_match(self):
        with tempfile.TemporaryDirectory() as source, tempfile.TemporaryDirectory() as catalog:
            write_program(source, "2026.11")
            write_catalog(catalog)
            result = run_cut(
                ["2027.01", "--note-en", "One.", "--note-de", "Eins.", "--source", source, "--catalog", catalog]
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("2026.11", result.stderr + result.stdout)

    def test_a_program_that_imports_its_setup_page_must_include_that_file(self):
        with tempfile.TemporaryDirectory() as source, tempfile.TemporaryDirectory() as catalog:
            write_program(source, "2027.02")
            (Path(source) / "wifi_setup.py").unlink()
            write_catalog(catalog)
            result = run_cut(
                ["2027.02", "--note-en", "One.", "--note-de", "Eins.", "--source", source, "--catalog", catalog]
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("wifi_setup.py", result.stderr + result.stdout)

    def test_an_invalid_month_is_refused(self):
        result = run_cut(["2026.13", "--note-en", "One.", "--note-de", "Eins."])
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("year and month", result.stderr + result.stdout)

    def test_the_tag_must_match_the_guide(self):
        guide = None
        for line in (ROOT / "docs" / "conf.py").read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if stripped.startswith('release = "'):
                guide = stripped.split('"', 2)[1]
        self.assertIsNotNone(guide)
        matched = run_cut(["--check-tag", "v" + guide, "--catalog", str(CATALOG)])
        self.assertEqual(matched.returncode, 0, matched.stderr)
        self.assertIn(matched.stdout.strip(), ("latest", "older"))
        other = "2026.11" if guide == "2025.03" else "2025.03"
        refused = run_cut(["--check-tag", "v" + other, "--catalog", str(CATALOG)])
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn("user guide", refused.stderr + refused.stdout)
        missing = run_cut(["--check-tag", "v1999.01", "--catalog", str(CATALOG)])
        self.assertNotEqual(missing.returncode, 0)
        notes = run_cut(["--notes-for", "v" + guide, "--catalog", str(CATALOG)])
        self.assertEqual(notes.returncode, 0, notes.stderr)
        self.assertIn("same version", notes.stdout)
        self.assertIn("dieselbe Nummer", notes.stdout)

    def test_uncommitted_program_files_are_refused(self):
        source = ROOT / "micropython"
        if not (source / "version.py").is_file():
            self.skipTest("working program is not present")
        version = (source / "version.py").read_text(encoding="utf-8")
        recorded = version.split('VERSION = "', 1)[1].split('"', 1)[0]
        result = run_cut(
            [
                recorded,
                "--note-en",
                "One.",
                "--note-de",
                "Eins.",
                "--source",
                str(source),
            ]
        )
        self.assertNotEqual(result.returncode, 0)
        text = result.stderr + result.stdout
        self.assertTrue(
            any(phrase in text for phrase in ("uncommitted", "already", "user guide")),
            text,
        )


if __name__ == "__main__":
    unittest.main()
