"""Prepare a release from the "Unreleased" section of CHANGELOG.md.

Moves that section under a version number and a date, and writes the same number
to .claude-plugin/plugin.json. The second number goes up by one, unless
plugin.json already has a version that hasn't been released: then that one is used.

If "Unreleased" is empty, no files change. The version and its notes are written
out either way, so a run that stopped halfway can be repeated.

Usage: prepare_release.py NOTES_FILE   (prints the version)
"""
import datetime
import json
import os
import pathlib
import re
import sys

CHANGELOG = pathlib.Path("CHANGELOG.md")
MANIFEST = pathlib.Path(".claude-plugin/plugin.json")


def section(text, title):
    """Return the body under '## <title>', up to the next '## ' heading."""
    match = re.search(rf"^## {title}[^\n]*\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match.group(1).strip() if match else None


def main(notes_file):
    text = CHANGELOG.read_text(encoding="utf-8")
    raw = MANIFEST.read_text(encoding="utf-8")
    version = json.loads(raw)["version"]
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        sys.exit(f"plugin.json: '{version}' is not a version like 0.4.0")

    new = section(text, "Unreleased")
    if new is None:
        sys.exit('CHANGELOG.md has no "## Unreleased" section')

    if new:
        if section(text, re.escape(version) + " ") is not None:
            major, minor, _ = map(int, version.split("."))
            old, version = version, f"{major}.{minor + 1}.0"
            raw = raw.replace(f'"version": "{old}"', f'"version": "{version}"', 1)
            if json.loads(raw)["version"] != version:
                sys.exit("Could not write the new version to plugin.json")
            MANIFEST.write_text(raw, encoding="utf-8")
        today = datetime.datetime.now(datetime.timezone.utc).date()
        text = text.replace("## Unreleased\n", f"## Unreleased\n\n## {version} - {today}\n", 1)
        CHANGELOG.write_text(text, encoding="utf-8")

    notes = section(text, re.escape(version) + " ")
    if not notes:
        sys.exit(f"CHANGELOG.md has no notes for {version}")
    # Relative links don't work on the release page, so point them at the tagged files.
    base = f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/blob/v{version}/"
    notes = re.sub(r"\]\((?!https?:|#)", f"]({base}", notes)
    pathlib.Path(notes_file).write_text(notes + "\n", encoding="utf-8")
    print(version)


if __name__ == "__main__":
    main(sys.argv[1])
