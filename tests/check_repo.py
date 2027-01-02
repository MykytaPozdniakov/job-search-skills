"""Check that the files of this repository agree with each other.

Needs only Python and git. Nothing is sent anywhere, and Claude isn't used.

Usage: python tests/check_repo.py

Prints one line per problem, with the file and the line, and ends with code 1
if there are any. The checks are numbered 1 to 7 below.
"""
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# The folders and files where people keep their own data. The .gitkeep files
# only hold the empty folders in place.
PERSONAL_FOLDERS = ("import/", "cv/", "cover-letters/", "job-posts/", "interview-prep/")
PERSONAL_FILES = {
    "search-config.md", "candidate-profile.md", "applications.md",
    "application-history.md", "job-search-seen.md",
}
# Made-up people for the tests live here, in files with the same names.
MADE_UP = "tests/scenarios/"

# Link targets that stand for "a link goes here" in a template.
SAMPLE_TARGETS = {"link"}

# The config template is kept twice. The only difference allowed: the copy in
# the repository links the skills, and the copy inside the skill names them.
TEMPLATE = "search-config.example.md"
TEMPLATE_SKILL = "skills/job-search/SKILL.md"
ALLOWED_DIFFERENCES = [(r"\[([a-z-]+)\]\(skills/\1/SKILL\.md\)", r"\1")]

READMES = ("README.md", "README.uk.md")
MAX_DESCRIPTION = 1024

problems = []


def problem(path, line, text):
    problems.append(f"{path}:{line}: {text}")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def git_files(*options):
    out = subprocess.run(["git", "ls-files", "-z", *options], cwd=ROOT, check=True,
                         capture_output=True, text=True, encoding="utf-8").stdout
    return sorted(path for path in out.split("\0") if path)


def without_code(text):
    """Blank out code blocks, keeping the number of lines. Yields (number, line)."""
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        mark = re.match(r"\s*(`{3,}|~{3,})", line)
        if fence:
            # A block ends with the same mark, at least as long, and nothing after it.
            if mark and mark[1].startswith(fence) and not line.strip().strip(fence[0]):
                fence = None
            yield number, ""
        elif mark:
            fence = mark[1]
            yield number, ""
        else:
            yield number, line


def headings(path):
    """Return (line, level, text) for every heading outside code blocks."""
    found = []
    for number, line in without_code(read(path)):
        match = re.match(r"(#+) +(.+?)\s*$", line)
        if match:
            found.append((number, len(match[1]), match[2]))
    return found


def anchors(path):
    """The anchors GitHub gives to the headings of a file."""
    result = set()
    for _, _, text in headings(path):
        text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text).lower()
        slug = re.sub(r"[^\w\- ]", "", text).replace(" ", "-")
        name, number = slug, 0
        while name in result:
            number += 1
            name = f"{slug}-{number}"
        result.add(name)
    return result


def skills():
    return sorted(path.parent.name for path in ROOT.glob("skills/*/SKILL.md"))


def check_links(files):
    """1. Relative links lead to files and headings that exist."""
    for path in files:
        for number, line in without_code(read(path)):
            line = re.sub(r"`[^`]*`", "", line)
            targets = re.findall(r"\]\(\s*<?([^)\s>]+)", line)
            targets += re.findall(r"""(?:src|href)=["']([^"']+)""", line)
            for target in targets:
                if re.match(r"[a-z][a-z+.-]*:|//", target, re.I) or target in SAMPLE_TARGETS:
                    continue
                name, _, anchor = target.partition("#")
                full = os.path.normpath(os.path.join(os.path.dirname(path), name)) if name else path
                full = full.replace(os.sep, "/")
                if full.startswith("../") or not (ROOT / full).exists():
                    problem(path, number, f"the link {target} leads to no file")
                elif anchor and full.endswith(".md") and anchor not in anchors(full):
                    problem(path, number, f"{full} has no heading for #{anchor}")


def check_steps():
    """2. Steps are numbered in order, and mentions of a step lead to one."""
    steps = {}
    for skill in skills():
        path = f"skills/{skill}/SKILL.md"
        steps[skill] = []
        for number, _, text in headings(path):
            match = re.match(r"Step (\d+)\b", text)
            if match:
                steps[skill].append(int(match[1]))
                if int(match[1]) != len(steps[skill]):
                    problem(path, number, f"this is step {match[1]}, but step {len(steps[skill])} comes next")
    # "step 3", "steps 2 to 4", "step 3 of the `create-cv` skill"
    mention = re.compile(r"\bsteps? (\d+)(?:(?: to |-| and )(\d+))?(?: (?:of|in) (?:the )?`([a-z-]+)`)?", re.I)
    for skill in steps:
        path = f"skills/{skill}/SKILL.md"
        for number, line in without_code(read(path)):
            if line.startswith("#"):
                continue
            for first, last, other in mention.findall(line):
                target = other or skill
                if target not in steps:
                    problem(path, number, f"there is no skill {target}")
                    continue
                for step in filter(None, (first, last)):
                    if int(step) not in steps[target]:
                        problem(path, number, f"{target} has no step {step}")


def check_template():
    """3. Both copies of the config template are the same."""
    text = read(TEMPLATE_SKILL)
    match = re.search(r"^(`{4,})markdown\n(# Search config\n.*?)^\1\s*$", text, re.M | re.S)
    if not match:
        problem(TEMPLATE_SKILL, 1, "the config template isn't here")
        return
    start = text.count("\n", 0, match.start(2))
    example = read(TEMPLATE)
    for pattern, replacement in ALLOWED_DIFFERENCES:
        example = re.sub(pattern, replacement, example)
    ours, theirs = match[2].rstrip().splitlines(), example.rstrip().splitlines()
    for index in range(max(len(ours), len(theirs))):
        a = ours[index] if index < len(ours) else "(nothing)"
        b = theirs[index] if index < len(theirs) else "(nothing)"
        if a != b:
            # Only the first one: after an extra line, all the rest differ too.
            problem(TEMPLATE_SKILL, start + index + 1,
                    f"differs from {TEMPLATE}:{index + 1}\n    here:  {a}\n    there: {b}")
            return


def check_statuses(files):
    """4. Every list of all statuses is the same as the one job-search creates.

    The template is a table "Status | Meaning". A copy with that heading must be
    the same word for word. Other tables that start with "Status" explain it in
    their own words, so only the names in the first column are compared.
    """
    tables = []
    for path in files:
        lines = read(path).splitlines()
        for index, line in enumerate(lines):
            if not re.match(r"\|\s*Status\s*\|", line) or not re.match(r"\|[\s:|-]+\|\s*$", "".join(lines[index + 1:index + 2])):
                continue
            rows = []
            for row in lines[index + 2:]:
                if not row.startswith("|"):
                    break
                rows.append([cell.strip() for cell in row.strip().strip("|").split("|")])
            header = [cell.strip() for cell in line.strip().strip("|").split("|")]
            tables.append((path, index + 1, header, rows))
    main = [table for table in tables if table[0] == TEMPLATE_SKILL and table[2] == ["Status", "Meaning"]]
    if len(main) != 1:
        problem(TEMPLATE_SKILL, 1, f"expected one table of statuses, found {len(main)}")
        return
    names = [row[0] for row in main[0][3]]
    for path, number, header, rows in tables:
        # One row can name several: "`rejected`, `withdrawn` or `closed`".
        found = [name for row in rows for name in re.findall(r"`([^`]+)`", row[0]) or [row[0]]]
        if header == ["Status", "Meaning"]:
            same = rows == main[0][3]
        else:
            same = sorted(found) == sorted(names)
        if not same:
            what = [f"missing: {name}" for name in names if name not in found]
            what += [f"unknown: {name}" for name in found if name not in names]
            problem(path, number, f"the statuses differ from {TEMPLATE_SKILL}:{main[0][1]} ("
                                  + (", ".join(what) or "another order or meaning") + ")")


def check_descriptions():
    """5. Each skill is named as its folder and has a description that fits."""
    for folder in sorted(path for path in (ROOT / "skills").iterdir() if path.is_dir()):
        path = f"skills/{folder.name}/SKILL.md"
        if not (ROOT / path).exists():
            problem(path, 1, "the file is missing")
            continue
        header = re.match(r"---\n(.*?\n)---\n", read(path), re.S)
        fields = {}
        for number, line in enumerate(header[1].splitlines() if header else [], 2):
            key, colon, value = line.partition(":")
            if colon and re.fullmatch(r"[a-z-]+", key):
                fields[key] = (number, value.strip())
        number, name = fields.get("name", (1, ""))
        if name != folder.name:
            problem(path, number, f"the name is \"{name}\", but the folder is {folder.name}")
        number, text = fields.get("description", (1, ""))
        if not text:
            problem(path, number, "there is no description")
        elif len(text) > MAX_DESCRIPTION:
            problem(path, number, f"the description has {len(text)} characters, the limit is {MAX_DESCRIPTION}")


def check_readmes():
    """6. Both READMEs have the same sections and the same skills."""
    shapes = {path: [level for _, level, _ in headings(path)] for path in READMES}
    counts = [len(shapes[path]) for path in READMES]
    if shapes[READMES[0]] != shapes[READMES[1]]:
        problem(READMES[1], 1, f"has {counts[1]} headings, {READMES[0]} has {counts[0]}, or their levels differ")
    for path in READMES:
        listed = {}
        for number, line in without_code(read(path)):
            match = re.match(r"\| *\[[^\]]+\]\(skills/([^/)]+)/SKILL\.md\)", line)
            if match:
                listed[match[1]] = number
        for skill in skills():
            if skill not in listed:
                problem(path, 1, f"the table of skills has no {skill}")
        for skill in sorted(set(listed) - set(skills())):
            problem(path, listed[skill], f"there is no skill {skill}")


def check_personal_files():
    """7. No personal files are in git."""
    for path in git_files():
        if path.startswith(MADE_UP):
            continue
        name = path.rsplit("/", 1)[-1]
        in_folder = path.lower().startswith(PERSONAL_FOLDERS) and name != ".gitkeep"
        if in_folder or name.lower() in PERSONAL_FILES:
            problem(path, 1, "this is a personal file, it must not be in git")


def main():
    # New files that aren't committed yet count too, except in check 7.
    files = [path for path in git_files("--cached", "--others", "--exclude-standard")
             if path.endswith(".md") and (ROOT / path).exists()]
    check_links(files)
    check_steps()
    check_template()
    check_statuses([path for path in files if not path.startswith(MADE_UP)])
    check_descriptions()
    check_readmes()
    check_personal_files()
    for line in problems:
        print(line)
    print(f"{len(problems)} problem(s)." if problems else f"OK: {len(files)} Markdown files, {len(skills())} skills.")
    return 1 if problems else 0


if __name__ == "__main__":
    # Windows may print in an old encoding that has no Ukrainian letters.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
