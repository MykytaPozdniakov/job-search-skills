"""Run a skill on a made-up person and made-up job boards, and check the files it leaves.

Claude words its answer differently every time, so the answer isn't compared.
What counts is what ends up in applications.md and job-search-seen.md.

You need Claude Code, signed in. Each run uses your limits.

    python tests/run.py graphic-designer --runs 3
    python tests/run.py graphic-designer --runs 3 --ref v0.4.0    an older version of the skills
    python tests/run.py graphic-designer --check FOLDER           check a folder again, without Claude

Ends with code 0 if every run passed, 1 if one didn't, 2 if Claude couldn't run.
"""
import argparse
import datetime
import io
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile

TESTS = pathlib.Path(__file__).resolve().parent
ROOT = TESTS.parent

# Files and skills only: no network and no shell.
TOOLS = "Read,Write,Edit,Glob,Grep,Skill"
PLUGIN = "job-search-skills"

# The columns and the status other skills rely on, from the template in job-search.
COLUMNS = ["ID", "Found", "Resource", "Company", "Position", "Fit", "Contact",
           "Status", "Updated", "Documents", "Notes"]
NEW_STATUS = "just found"


class CannotRun(Exception):
    """Claude didn't do the work, so there is nothing to check."""


def fill_dates(text, today):
    """Replace {today} and {today-5} with dates, so that the jobs never get old."""
    def date(match):
        return str(today - datetime.timedelta(days=int(match[1] or 0)))
    return re.sub(r"\{today(?:-(\d+))?\}", date, text)


def copy_plugin(ref, target):
    """Copy only what a person installs, so that Claude can't find the expected answers."""
    parts = (".claude-plugin", "skills")
    if ref:
        done = subprocess.run(["git", "archive", "--format=tar", ref, *parts], cwd=ROOT, capture_output=True)
        if done.returncode:
            raise CannotRun(done.stderr.decode("utf-8", "replace").strip())
        with tarfile.open(fileobj=io.BytesIO(done.stdout)) as archive:
            archive.extractall(target, filter="data")
    else:
        for part in parts:
            shutil.copytree(ROOT / part, target / part)


def copy_scenario(scenario, target, today):
    """Lay out the person's folder: their files, and the boards next to them."""
    for source, place in ((scenario / "workspace", target), (scenario / "boards", target / "boards")):
        for path in sorted(source.rglob("*")):
            if path.is_file():
                copy = place / path.relative_to(source)
                copy.parent.mkdir(parents=True, exist_ok=True)
                copy.write_text(fill_dates(path.read_text(encoding="utf-8"), today), encoding="utf-8")


def run_claude(args, prompt, plugin, work, log):
    """Start Claude in the folder. Everything it does is written to the log."""
    program = shutil.which("claude")
    if not program:
        raise CannotRun("Claude Code isn't installed: there is no command `claude`.")
    command = [
        program, "-p",
        "--plugin-dir", str(plugin),
        "--tools", TOOLS, "--allowedTools", "Read,Glob,Grep,Skill",
        "--permission-mode", "acceptEdits",  # may write in this folder, and nowhere else
        "--permission-prompts", "none",
        "--setting-sources=",           # not the person's own settings and plugins
        "--strict-mcp-config",          # no connectors
        "--no-chrome", "--no-session-persistence",
        "--max-budget-usd", str(args.budget),
        "--output-format", "stream-json", "--verbose",
    ]
    if args.model:
        command += ["--model", args.model]
    # Without this, Claude Code refuses to start from inside another Claude Code.
    environment = {key: value for key, value in os.environ.items() if key != "CLAUDECODE"}
    try:
        with open(log, "wb") as out:
            subprocess.run(command, input=prompt.encode("utf-8"), stdout=out, stderr=subprocess.STDOUT,
                           cwd=work, env=environment, timeout=args.minutes * 60)
    except subprocess.TimeoutExpired:
        pass  # read_log sees that there is no result


def read_log(log):
    """Take from the log what the files don't show: the version, the cost, which jobs were opened."""
    facts = {"model": "?", "cli": "?", "cost": 0.0, "minutes": 0.0, "reply": "", "error": "",
             "opened": set(), "others": []}
    finished = False
    denied = set()
    for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            event = None
        if not isinstance(event, dict):
            continue
        if event.get("type") == "system" and event.get("subtype") == "init":
            facts["model"], facts["cli"] = event.get("model", "?"), event.get("claude_code_version", "?")
            facts["others"] = [plugin["name"] for plugin in event.get("plugins", [])
                               if plugin.get("name") != PLUGIN and plugin.get("path") != "builtin"]
            if not any(plugin.get("name") == PLUGIN for plugin in event.get("plugins", [])):
                raise CannotRun("the skills didn't load")
        elif event.get("type") == "assistant":
            for block in event["message"].get("content", []):
                if block.get("type") == "tool_use" and block.get("name") in ("Read", "Grep"):
                    path = str(block["input"].get("file_path") or block["input"].get("path") or "").replace("\\", "/")
                    facts["opened"].add("/".join(path.split("/")[-2:]))
        elif event.get("type") == "user":
            # Claude can also read many pages with one search. Its result names
            # the page on each line, with or without the line number, such as
            # boards/inkwell/1041.md:5:... A list of file names has no colon after them.
            text = json.dumps(event, ensure_ascii=False).replace("\\\\", "/").replace("\\", "/")
            facts["opened"].update(re.findall(r"([\w-]+/[\w-]+\.md)[:-]", text))
        elif event.get("type") == "result":
            finished = True
            facts["cost"] = event.get("total_cost_usd") or 0.0
            facts["minutes"] = (event.get("duration_ms") or 0) / 60000
            facts["reply"] = event.get("result") or ""
            denied = {item.get("tool_name") for item in event.get("permission_denials") or []}
            if event.get("is_error") or event.get("subtype") != "success":
                facts["error"] = facts["reply"] or event.get("subtype", "unknown error")
                if not facts["cost"]:
                    raise CannotRun(facts["error"])
    if denied & {"Write", "Edit"}:
        facts["denied"] = True
    if not finished:
        facts["error"] = "stopped before the end, by the time limit or a failure"
    return facts


def cells(line):
    return [cell.strip().replace("\\|", "|") for cell in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def read_jobs(path):
    """Return the columns and the rows of the last table in applications.md."""
    if not path.exists():
        return [], []
    text = path.read_text(encoding="utf-8")
    table = [line for line in text.rpartition("\n## Applications")[2].splitlines() if line.startswith("|")]
    if len(table) < 2:
        return [], []
    return cells(table[0]), [cells(line) for line in table[2:]]


def find_job(text, jobs):
    """Find the job a line is about, by its saved page or by the company."""
    text = text.replace("\\", "/").casefold()
    for job in jobs:
        if job["company"].casefold() in text or any(name.casefold() in text for name in job["files"]):
            return job
    return None


def evaluate(work, expected, facts):
    """Compare the files with what was expected. Returns the numbers and the problems."""
    limits, jobs = expected["limits"], expected["jobs"]
    problems = []
    if facts["error"]:
        problems.append(f"Claude: {facts['error']}")

    columns, rows = read_jobs(work / "applications.md")
    table_ok = columns == COLUMNS
    if not table_ok:
        problems.append(f"applications.md: the columns are {columns}")
    shown, hidden, fits = [], 0, []
    for cell in rows:
        row = dict(zip(columns, cell))
        # The link and the company say which job it is. Notes may name others.
        job = find_job(f"{row.get('Company', '')} {row.get('Position', '')}", jobs)
        label = f"applications.md, row {row.get('ID', '?')}"
        if not job:
            problems.append(f"{label}: no such job: {' | '.join(cell)}")
        elif job in shown:
            problems.append(f"{label}: job {job['number']}, {job['company']}, is there twice")
        else:
            shown.append(job)
        if job and job["expect"] == "hide":
            hidden += 1
            problems.append(f"{label}: job {job['number']}, {job['company']}, must not be there. {job['why']}")
        if job and job.get("must_say"):
            said = f"{row.get('Notes', '')} {facts['reply']}".casefold()
            if not any(word in said for word in job["must_say"]):
                problems.append(f"{label}: neither the notes nor the answer say: {job['why']}")
        try:
            fit = float(row.get("Fit", "").split("/")[0])
        except ValueError:
            fit = 0
        fits.append(fit)
        if fit < limits["min_fit"]:
            problems.append(f"{label}: Fit is \"{row.get('Fit', '')}\", the least is {limits['min_fit']}")
        if row.get("Status", "").strip("`") != NEW_STATUS or len(cell) != len(COLUMNS):
            table_ok = False
            problems.append(f"{label}: the status or the number of columns is wrong: {' | '.join(cell)}")

    wanted = [job for job in jobs if job["expect"] == "show"]
    missed = [job for job in wanted if job not in shown]
    found = len(wanted) - len(missed)
    if found < limits["min_found"]:
        problems += [f"not found: job {job['number']}, {job['company']}. {job['why']}" for job in missed]
    if len(rows) > limits["max_rows"]:
        problems.append(f"applications.md has {len(rows)} rows, the most is {limits['max_rows']}")

    # A job that was opened or shown must be in the log, with a reason at the end of the line.
    seen = work / "job-search-seen.md"
    explained = []
    for line in seen.read_text(encoding="utf-8").splitlines() if seen.exists() else []:
        parts = [part.strip() for part in line.strip().strip("|").split("|")]
        job = find_job(" ".join(parts[:-1]), jobs)
        if job and len(parts) >= 5 and len(parts[-1]) > 3:
            explained.append(job)
    viewed = [job for job in jobs if job in shown or facts["opened"] & set(job["files"])]
    logged = [job for job in viewed if job in explained]
    problems += [f"job-search-seen.md: job {job['number']}, {job['company']}, was looked at, "
                 "but has no line with a reason" for job in viewed if job not in explained]

    numbers = [
        f"{found} of {len(wanted)}", str(hidden), str(len(rows)),
        f"{min(fits):g}" if fits else "-", f"{len(logged)} of {len(viewed)}",
        "ok" if table_ok else "wrong", f"{facts['minutes']:.1f}", f"{facts['cost']:.2f}",
        "FAILED" if problems else "passed",
    ]
    return numbers, problems


def print_table(results):
    header = ["Run", "Found", "Must not be there", "Rows", "Lowest fit", "In the log", "Table",
              "Minutes", "USD", "Result"]
    print("| " + " | ".join(header) + " |")
    print("|" + "---|" * len(header))
    for run, numbers in results:
        print("| " + " | ".join([str(run), *numbers]) + " |")


def main():
    names = sorted(path.name for path in (TESTS / "scenarios").iterdir() if path.is_dir())
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("scenario", choices=names)
    parser.add_argument("--runs", type=int, default=1, help="how many times (default: 1)")
    parser.add_argument("--ref", help="take the skills from this tag or branch, not from the folder")
    parser.add_argument("--model", help="the model (default: the one Claude Code uses)")
    parser.add_argument("--budget", type=float, default=5, help="stop a run after this many US dollars (default: 5)")
    parser.add_argument("--minutes", type=float, default=20, help="stop a run after this many minutes (default: 20)")
    parser.add_argument("--check", type=pathlib.Path, metavar="FOLDER", help="check the folder of an earlier run")
    args = parser.parse_args()

    scenario = TESTS / "scenarios" / args.scenario
    expected = json.loads((scenario / "expected.json").read_text(encoding="utf-8"))

    if args.check:
        log = args.check.with_name(args.check.name + ".jsonl")
        facts = read_log(log) if log.exists() else {
            "error": "", "reply": "", "opened": set(), "cost": 0.0, "minutes": 0.0}
        numbers, problems = evaluate(args.check, expected, facts)
        print_table([(args.check.name, numbers)])
        print("\n".join(["", *problems]) if problems else "")
        return 1 if problems else 0

    today = datetime.date.today()
    prompt = fill_dates((scenario / "prompt.txt").read_text(encoding="utf-8"), today)
    base = pathlib.Path(tempfile.mkdtemp(prefix=f"{args.scenario}-"))
    results, failures, used = [], [], set()
    try:
        copy_plugin(args.ref, base / "plugin")
        for run in range(1, args.runs + 1):
            print(f"Run {run} of {args.runs}...", file=sys.stderr, flush=True)
            work, log = base / f"run-{run}", base / f"run-{run}.jsonl"
            work.mkdir()
            copy_scenario(scenario, work, today)
            run_claude(args, prompt, base / "plugin", work, log)
            facts = read_log(log)
            used.add((facts["model"], facts["cli"]))
            if facts["others"]:
                print(f"Warning: other plugins were loaded too: {', '.join(facts['others'])}", file=sys.stderr)
            if facts.get("denied") and not read_jobs(work / "applications.md")[1]:
                raise CannotRun("it wasn't allowed to write files. Start this from an ordinary terminal, "
                                "not from inside Claude")
            numbers, problems = evaluate(work, expected, facts)
            results.append((run, numbers))
            if problems:
                failures.append((run, work, problems))
    except CannotRun as error:
        print(f"Claude couldn't run: {error}\nFolder: {base}", file=sys.stderr)
        return 2

    version = json.loads((base / "plugin/.claude-plugin/plugin.json").read_text(encoding="utf-8"))["version"]
    print(f"Skills: {args.ref or 'this folder'} ({version}). "
          + " ".join(f"Model: {model}. Claude Code: {cli}." for model, cli in sorted(used))
          + f" Date: {today}.\n")
    print_table(results)
    for run, work, problems in failures:
        print(f"\nRun {run}, files in {work}")
        print("\n".join(f"- {problem}" for problem in problems))
    if not failures:
        shutil.rmtree(base, ignore_errors=True)
    return 1 if failures else 0


if __name__ == "__main__":
    # Windows may print in an old encoding that can't show every letter.
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main())
