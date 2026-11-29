#!/usr/bin/env python3
"""Freeze the Solar Flare Alert program as one catalog release.

The program is edited in micropython/. This command copies that program
into tools/versions/<version>/ and marks it as the only latest release.
It does not commit, tag, or upload anything.

The external Wi-Fi library is never part of a release.
"""

import ast
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "micropython"
CATALOG = ROOT / "tools"
ORDER = ("wifi_setup.py", "version.py", "solar_flare_alert.py")
FORBIDDEN = "wifi_manager.py"


def fail(message):
    raise SystemExit(message)


def version_pattern(version):
    if len(version) != 7 or version[4] != ".":
        return False
    year, month = version.split(".", 1)
    return year.isdigit() and month.isdigit() and 2000 <= int(year) <= 2099 and 1 <= int(month) <= 12


def read_version(source):
    path = Path(source) / "version.py"
    if not path.is_file():
        fail("version.py is missing")
    text = path.read_text(encoding="utf-8")
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("VERSION") and "=" in stripped:
            value = ast.literal_eval(stripped.split("=", 1)[1].strip())
            if not isinstance(value, str):
                fail("VERSION must be a string")
            return value
    fail("version.py has no VERSION")


def imports_module(source, module):
    text = (Path(source) / "solar_flare_alert.py").read_text(encoding="utf-8")
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("import %s" % module) or stripped.startswith("from %s import" % module):
            return True
    return False


def program_files(source):
    source = Path(source)
    if not (source / "solar_flare_alert.py").is_file():
        fail("solar_flare_alert.py is missing")
    names = ["version.py", "solar_flare_alert.py"]
    if imports_module(source, "wifi_setup"):
        if not (source / "wifi_setup.py").is_file():
            fail("the program imports wifi_setup, and wifi_setup.py is missing")
        names.insert(0, "wifi_setup.py")
    if imports_module(source, FORBIDDEN):
        print(
            "The program still calls the external Wi-Fi library. "
            "That library stays on the lamp and is not copied into the release.",
            file=sys.stderr,
        )
    if FORBIDDEN in names:
        fail("refusing to publish wifi_manager.py")
    return tuple(name for name in ORDER if name in names)


def load_catalog(catalog):
    path = Path(catalog) / "versions.json"
    if not path.is_file():
        fail("versions.json is missing")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        fail("versions.json must be a list")
    return data


def find_release(catalog, version):
    found = [item for item in catalog if item.get("version") == version]
    if len(found) > 1:
        fail("version %s is listed more than once" % version)
    return found[0] if found else None


def repo_root():
    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        return None
    return Path(result.stdout.strip())


def ensure_clean(paths):
    root = repo_root()
    if root is None:
        return
    relative = []
    for path in paths:
        try:
            relative.append(str(path.resolve().relative_to(root)))
        except ValueError:
            return
    result = subprocess.run(
        ["git", "status", "--porcelain", "--", *relative],
        cwd=root,
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        fail(result.stderr.strip() or "git status failed")
    if result.stdout.strip():
        fail("the program has uncommitted changes. Commit them, or pass --allow-dirty.")


def write_catalog(catalog_dir, catalog):
    path = Path(catalog_dir) / "versions.json"
    path.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def read_docs_release(root):
    path = Path(root) / "docs" / "conf.py"
    if not path.is_file():
        fail("docs/conf.py is missing")
    found = None
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("release") and "=" in stripped:
            raw = stripped.split("=", 1)[1].strip()
            if raw.startswith(("'", '"')):
                found = ast.literal_eval(raw)
    if not isinstance(found, str) or not found:
        fail("docs/conf.py has no release")
    return found


def release_notes(item):
    notes = item.get("notes") or {}
    english = notes.get("en") or ""
    german = notes.get("de") or ""
    if not english or not german:
        fail("release %s has no English and German notes" % item.get("version"))
    version = item["version"]
    return (
        "Solar Flare Alert %s\n\n"
        "%s\n\n"
        "%s\n\n"
        "The user guide for this release has the same version, %s. "
        "It is the documentation in this tag.\n\n"
        "Die Anleitung zu dieser Version hat dieselbe Nummer, %s. "
        "Sie ist die Dokumentation in diesem Tag.\n"
    ) % (version, english, german, version, version)


def lookup_tag(tag, catalog_dir):
    if not tag.startswith("v"):
        fail("a release tag starts with v, for example v2026.11")
    version = tag[1:]
    if not version_pattern(version):
        fail("tag %s is not a year and month" % tag)
    item = find_release(load_catalog(catalog_dir), version)
    if item is None:
        fail("tag %s has no entry in versions.json" % tag)
    guide = read_docs_release(Path(catalog_dir).resolve().parent)
    if guide != version:
        fail("the user guide says %s, and the tag is %s" % (guide, version))
    return item


def cut(version, note_en, note_de, source, catalog_dir, allow_dirty):
    if not version_pattern(version):
        fail("a version is a year and month, for example 2026.11")
    if not note_en or not note_de:
        fail("a release needs an English note and a German note")
    source = Path(source)
    recorded = read_version(source)
    if recorded != version:
        fail("version.py says %s, not %s" % (recorded, version))
    guide_path = Path(catalog_dir).resolve().parent / "docs" / "conf.py"
    if guide_path.is_file():
        guide = read_docs_release(guide_path.parent.parent)
        if guide != version:
            fail("the user guide says %s, not %s" % (guide, version))
    names = program_files(source)
    paths = [source / name for name in names]
    if not allow_dirty:
        ensure_clean(paths)
    catalog = load_catalog(catalog_dir)
    if find_release(catalog, version) is not None:
        fail("version %s is already in the catalog" % version)
    destination = Path(catalog_dir) / "versions" / version
    if destination.exists():
        fail("version directory already exists: %s" % destination)
    destination.mkdir(parents=True)
    try:
        for name in names:
            shutil.copy2(source / name, destination / name)
    except Exception:
        shutil.rmtree(destination)
        raise
    for item in catalog:
        item["latest"] = False
    catalog.append(
        {
            "version": version,
            "date": version.replace(".", "-"),
            "latest": True,
            "files": [
                {"name": name, "file": "versions/%s/%s" % (version, name)}
                for name in names
            ],
            "notes": {"en": note_en, "de": note_de},
        }
    )
    write_catalog(catalog_dir, catalog)
    print("Froze Solar Flare Alert %s (%s)." % (version, ", ".join(names)))
    print("Commit tools/versions.json and tools/versions/%s, then tag v%s." % (version, version))


def parse_args(argv):
    args = {
        "version": None,
        "note_en": None,
        "note_de": None,
        "source": SOURCE,
        "catalog": CATALOG,
        "allow_dirty": False,
        "check_tag": None,
        "notes_for": None,
    }
    index = 0
    while index < len(argv):
        item = argv[index]
        if item == "--allow-dirty":
            args["allow_dirty"] = True
        elif item in ("--note-en", "--note-de", "--source", "--catalog", "--check-tag", "--notes-for"):
            index += 1
            if index >= len(argv):
                fail("missing value for %s" % item)
            key = {
                "--note-en": "note_en",
                "--note-de": "note_de",
                "--source": "source",
                "--catalog": "catalog",
                "--check-tag": "check_tag",
                "--notes-for": "notes_for",
            }[item]
            args[key] = argv[index]
        elif item.startswith("--"):
            fail("unknown argument %s" % item)
        elif args["version"] is None:
            args["version"] = item
        else:
            fail("unexpected argument %s" % item)
        index += 1
    return args


def main(argv):
    args = parse_args(argv)
    if args["check_tag"] and args["notes_for"]:
        fail("use either --check-tag or --notes-for")
    if args["check_tag"]:
        item = lookup_tag(args["check_tag"], args["catalog"])
        print("latest" if item.get("latest") is True else "older")
        return
    if args["notes_for"]:
        item = lookup_tag(args["notes_for"], args["catalog"])
        sys.stdout.write(release_notes(item))
        return
    if not args["version"]:
        fail(
            "usage: cut_release.py VERSION --note-en TEXT --note-de TEXT\n"
            "       cut_release.py --check-tag vYYYY.MM\n"
            "       cut_release.py --notes-for vYYYY.MM"
        )
    cut(
        args["version"],
        args["note_en"],
        args["note_de"],
        args["source"],
        args["catalog"],
        args["allow_dirty"],
    )


if __name__ == "__main__":
    main(sys.argv[1:])
