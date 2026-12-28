#!/usr/bin/env python3
"""The change notes of the handbook: one small file for each pull request in changes/, joined at a release.

usage:
  python tools/changes.py check [--base COMMIT]
  python tools/changes.py join X.Y.Z [--date YYYY-MM-DD]
  python tools/changes.py carry X.Y.Z --base COMMIT --release COMMIT

A file changes/<number or branch>.md has one line for each change, "- <Kind>: <text>", and nothing else. changes/README.md gives the kinds and an example.

`check` fails on a file that is not right. With --base it also compares the work tree with that commit: the pull request adds or changes at least one note, and it does not edit the sections of CHANGELOG.md. A release is the one exception: it adds a section "## [X.Y.Z] - YYYY-MM-DD" to CHANGELOG.md and removes the notes.

`join` moves the notes to a new section of CHANGELOG.md, under one heading for each kind, and removes the files.

`carry` brings such a section to the work tree, which is a newer main. `--release` is the commit that `join` made and `--base` the commit before it. The
section comes from the release, and the notes that the release used go away. A note whose text is no longer the one that the release used stays.
"""

import argparse
import datetime
import os
import pathlib
import re
import subprocess
import sys

KINDS = ("Safety", "Added", "Changed", "Fixed", "Removed")     # the order of the headings in a section
NAME = re.compile(r"^[a-z0-9]+([._-][a-z0-9]+)*\.md$")
NOTE = re.compile(r"^- ([A-Z][a-z]+): (\S.*)$")
VERSION = re.compile(r"^\d+\.\d+\.\d+$")
SECTION = re.compile(r"^## \[(\d+\.\d+\.\d+)\] - (\d{4}-\d{2}-\d{2})$", re.M)
FOLDER, LOG = "changes", "CHANGELOG.md"


def names(root):
    folder = os.path.join(root, FOLDER)
    return sorted((n for n in os.listdir(folder) if n != "README.md" and not n.startswith(".")), key=order)


def order(name):
    """The notes in the order of their numbers, then the names of branches."""
    m = re.match(r"\d+", name)
    return (0, int(m.group()), name) if m else (1, 0, name)


def read(root):
    """The notes as (kind, text), in the order of the files, and the problems of the files."""
    notes, problems = [], []
    for name in names(root):
        where = f"{FOLDER}/{name}"
        if not NAME.match(name):
            problems.append(f"{where}: name the file after the number or the branch of the pull request, as 31.md or p2-plan.md, in small letters")
            continue
        text = pathlib.Path(root, FOLDER, name).read_text(encoding="utf-8")
        if not text.strip():
            problems.append(f"{where}: the file is empty")
        for i, line in enumerate(text.splitlines(), 1):
            if not line.strip():
                continue
            m = NOTE.match(line)
            if not m or m.group(1) not in KINDS:
                problems.append(f"{where}:{i}: write one change on one line as \"- <Kind>: <text>\", where the kind is {', '.join(KINDS)}")
            elif not m.group(2).endswith((".", ")")):
                problems.append(f"{where}:{i}: the note is a sentence and ends with a full stop")
            else:
                notes.append((m.group(1), m.group(2)))
    return notes, problems


def git(root, *args):
    return subprocess.run(["git", "-C", root, *args], check=True, capture_output=True, text=True).stdout


def released(log):
    """The sections of the releases, without the words above the first one."""
    first = SECTION.search(log)
    return log[first.start():] if first else ""


def compare(root, base):
    """The problems of the difference between the commit `base` and the work tree."""
    old_log = git(root, "show", f"{base}:{LOG}")
    new_log = pathlib.Path(root, LOG).read_text(encoding="utf-8")
    new_sections = set(SECTION.findall(new_log)) - set(SECTION.findall(old_log))
    if new_sections:
        left = names(root)
        return [f"{LOG} has a new section, and these notes are still there: {', '.join(left)}"] if left else []
    problems = []
    if released(new_log) != released(old_log) or "## Unreleased" in new_log:
        problems.append(f"{LOG} is written by `python tools/changes.py join` at a release: put the note in {FOLDER}/<number or branch>.md")
    changed = git(root, "diff", "--name-only", "--diff-filter=AMR", base, "--", FOLDER).split()
    changed += git(root, "ls-files", "--others", "--exclude-standard", "--", FOLDER).split()
    if not [c for c in changed if c != f"{FOLDER}/README.md"]:
        problems.append(f"the pull request has no change note: add {FOLDER}/<number or branch>.md ({FOLDER}/README.md)")
    return problems


def insert(log, section):
    """The log with a new section above the other ones."""
    first = SECTION.search(log)
    if first:
        return log[:first.start()] + section + "\n" + log[first.start():]
    return log.rstrip("\n") + "\n\n" + section


def join(root, version, date):
    if not VERSION.match(version):
        raise SystemExit(f"changes: {version} is not a version as 0.1.2")
    datetime.date.fromisoformat(date)
    notes, problems = read(root)
    if problems:
        raise SystemExit("\n".join(problems))
    if not notes:
        raise SystemExit(f"changes: {FOLDER}/ has no note, so there is nothing to release")
    path = pathlib.Path(root, LOG)
    log = path.read_text(encoding="utf-8")
    if f"## [{version}]" in log:
        raise SystemExit(f"changes: {LOG} has a section for {version} already")
    parts = [f"## [{version}] - {date}"]
    for kind in KINDS:
        lines = [f"- {text}" for k, text in notes if k == kind]
        if lines:
            parts += [f"### {kind}", "\n".join(lines)]
    section = "\n\n".join(parts) + "\n"
    path.write_text(insert(log, section), encoding="utf-8")
    for name in names(root):
        os.remove(os.path.join(root, FOLDER, name))
    print(f"{LOG} has the section {version} with {len(notes)} notes")


def notes_at(root, commit):
    """The files of the notes in a commit."""
    files = git(root, "ls-tree", "--name-only", commit, f"{FOLDER}/").splitlines()
    return [f for f in files if f != f"{FOLDER}/README.md"]


def carry(root, version, base, release):
    made = git(root, "show", f"{release}:{LOG}")
    sections = list(SECTION.finditer(made))
    k = next((k for k, m in enumerate(sections) if m.group(1) == version), None)
    if k is None:
        raise SystemExit(f"changes: {LOG} of {release} has no section for {version}")
    end = sections[k + 1].start() if k + 1 < len(sections) else len(made)
    path = pathlib.Path(root, LOG)
    log = path.read_text(encoding="utf-8")
    if f"## [{version}]" in log:
        raise SystemExit(f"changes: {LOG} has a section for {version} already")
    path.write_text(insert(log, made[sections[k].start():end].rstrip("\n") + "\n"), encoding="utf-8")
    left = set(notes_at(root, release))
    used = [f for f in notes_at(root, base) if f not in left]
    kept = []
    for name in used:
        note = pathlib.Path(root, name)
        if not note.exists():
            continue
        if note.read_text(encoding="utf-8") == git(root, "show", f"{base}:{name}"):
            note.unlink()
        else:
            kept.append(name)
    print(f"{LOG} has the section {version}, made from {len(used)} files")
    for name in kept:
        print(f"{name} has another text than the release used, so it stays for the next release")


def main(argv=None):
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap = argparse.ArgumentParser(description="Check and join the change notes of changes/.")
    ap.add_argument("--root", default=root, help=argparse.SUPPRESS)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="check the notes")
    c.add_argument("--base", default="", help="the commit that the pull request starts from")
    j = sub.add_parser("join", help="move the notes to a section of CHANGELOG.md")
    j.add_argument("version")
    j.add_argument("--date", default=datetime.date.today().isoformat())
    r = sub.add_parser("carry", help="bring the section of a release to a newer main")
    r.add_argument("version")
    r.add_argument("--base", required=True, help="the commit from which the release was made")
    r.add_argument("--release", required=True, help="the commit of the release, with the joined notes")
    a = ap.parse_args(argv)
    if a.cmd == "join":
        join(a.root, a.version, a.date)
        return 0
    if a.cmd == "carry":
        carry(a.root, a.version, a.base, a.release)
        return 0
    notes, problems = read(a.root)
    if a.base:
        problems += compare(a.root, a.base)
    for p in problems:
        print(p, file=sys.stderr)
    if not problems:
        print(f"{len(notes)} notes in {len(names(a.root))} files")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
