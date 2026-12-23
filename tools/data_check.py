#!/usr/bin/env python3
"""The check of the data folders data/<code>/<name>/ (docs/plan/44-numbers-and-data.md).

usage:
  python tools/data_check.py [--root DIR]        check each data folder
  python tools/data_check.py --sums FOLDER...    write SHA256SUMS of the folders again; the lines of the sources stay

A folder has:
  fetch.py       gets the source and checks the numbers; with --check it only checks them, without the network
  SHA256SUMS     the checksum of each file of extract/, raw/ and typed-again/, and of the source, which stays outside
  LICENSE.md     the licence, with the date when somebody read it, as "Read on 2026-12-22"
  CITATION.md    the source with its DOI or address, and a section "## Uncertainty"
  extract/       the part that the books use, under 2 MB
  raw/           in place of extract/, or beside it: files of the source byte for byte, with their faults; the form of a table is not checked
  typed-again/   for a table that was typed: the second typing, the same as the file of that name in extract/
"""

import argparse
import csv
import datetime
import hashlib
import os
import re
import subprocess
import sys

LIMIT = 2_000_000
CODE = re.compile(r"^[A-Z][0-9]+$")
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
READ = re.compile(r"\bRead on (\d{4}-\d{2}-\d{2})\b")
FILES = ("fetch.py", "SHA256SUMS", "LICENSE.md", "CITATION.md")
FOLDERS = ("extract", "raw", "typed-again")


def visible(folder):
    return sorted(n for n in os.listdir(folder) if not n.startswith(".") and n != "__pycache__")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def kept(folder):
    """The files with numbers, as names with / from the folder."""
    out = []
    for top in FOLDERS:
        for here, dirs, names in os.walk(os.path.join(folder, top)):
            dirs.sort()
            out += [os.path.relpath(os.path.join(here, n), folder).replace(os.sep, "/") for n in sorted(names) if n[0] != "."]
    return out


def sums(text):
    """The map from a name to its checksum, and the lines that are not right."""
    out, bad = {}, []
    for i, line in enumerate(text.splitlines(), 1):
        m = re.fullmatch(r"([0-9a-f]{64})  (\S.*)", line)
        if m:
            out[m[2]] = m[1]
        else:
            bad.append(i)
    return out, bad


def check_licence(text):
    m = READ.search(text)
    if not m:
        return ['LICENSE.md: say when the licence was read, as "Read on 2026-12-22"']
    try:
        datetime.date.fromisoformat(m[1])
    except ValueError:
        return [f"LICENSE.md: {m[1]} is not a date"]
    words = [w for line in text.replace(m[0], "").splitlines() if not line.startswith("#") for w in line.split()]
    return [] if len(words) >= 5 else ["LICENSE.md: say what the licence is"]


def check_citation(text):
    out = []
    if not re.search(r"https?://|doi:", text):
        out.append("CITATION.md: give the DOI or the address of the source")
    m = re.search(r"^## Uncertainty\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m or not m[1].strip():
        out.append('CITATION.md: a section "## Uncertainty" says how good the numbers are')
    return out


def check_csv(folder, name):
    with open(os.path.join(folder, name), newline="", encoding="utf-8") as f:
        rows = [r for r in csv.reader(line for line in f if not line.lstrip().startswith("#")) if r]
    if len(rows) < 2:
        return [f"{name}: no rows"]
    if len(set(rows[0])) != len(rows[0]) or "" in rows[0]:
        return [f"{name}: each column needs a name of its own"]
    return [f"{name}: row {i} has {len(r)} cells, and the header has {len(rows[0])}"
            for i, r in enumerate(rows[1:], 1) if len(r) != len(rows[0])]


def check_folder(folder):
    out = [f"no {n}" for n in FILES if not os.path.isfile(os.path.join(folder, n))]
    files = kept(folder)
    if not any(n.startswith(("extract/", "raw/")) for n in files):
        out.append("no file in extract/ or raw/")
    out += [f"{n} does not belong in a data folder" for n in visible(folder) if n not in FILES + FOLDERS]
    for name, test in (("LICENSE.md", check_licence), ("CITATION.md", check_citation)):
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            out += test(read(path))
    if os.path.isfile(os.path.join(folder, "SHA256SUMS")):
        want, bad = sums(read(os.path.join(folder, "SHA256SUMS")))
        out += [f"SHA256SUMS: line {i} is not a checksum, two spaces and a name" for i in bad]
        for n in files:
            if n not in want:
                out.append(f"SHA256SUMS: {n} is missing")
            elif want[n] != sha256(os.path.join(folder, n)):
                out.append(f"{n}: the file is not the one of SHA256SUMS")
        out += [f"SHA256SUMS: there is no file {n}" for n in want if "/" in n and n not in files]
        if not any("/" not in n for n in want):
            out.append("SHA256SUMS: the source has no checksum")
    size = sum(os.path.getsize(os.path.join(folder, n)) for n in files if n.startswith(("extract/", "raw/")))
    if size >= LIMIT:
        out.append(f"extract/ and raw/ have {size} bytes, and the limit is {LIMIT}")
    for n in files:
        if n.endswith(".csv") and not n.startswith("raw/"):
            out += check_csv(folder, n)
        if n.startswith("typed-again/"):
            first = "extract/" + n.split("/", 1)[1]
            if first not in files:
                out.append(f"{n}: there is no {first}")
            else:
                out += compare(folder, first, n)
    if not out:
        try:
            run = subprocess.run([sys.executable, "-I", os.path.join(folder, "fetch.py"), "--check"],
                                 capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=120)
            if run.returncode:
                out.append("fetch.py --check fails: " + (run.stdout + run.stderr).strip())
        except subprocess.TimeoutExpired:
            out.append("fetch.py --check takes more than two minutes")
    return out


def compare(folder, first, second):
    a, b = (read(os.path.join(folder, n)).splitlines() for n in (first, second))
    if len(a) != len(b):
        return [f"{second}: {len(b)} lines, and {first} has {len(a)}"]
    return [f"{second}: line {i} is {y!r}, and {first} has {x!r}" for i, (x, y) in enumerate(zip(a, b), 1) if x != y]


def check(root):
    """The faults of all the data folders, and their number."""
    top, faults, homes = os.path.join(root, "data"), [], {}
    if not os.path.isdir(top):
        return [], 0
    for code in visible(top):
        if not os.path.isdir(os.path.join(top, code)):
            continue
        if not CODE.match(code):
            faults.append(f"data/{code}: the name of the folder is the code of a volume, as P2")
            continue
        for name in visible(os.path.join(top, code)):
            where = f"data/{code}/{name}"
            if not NAME.match(name) or not os.path.isdir(os.path.join(root, where)):
                faults.append(f"{where}: a folder with small letters, digits and hyphens belongs here")
                continue
            if name in homes:
                faults.append(f"{where}: {homes[name]} has the same name, and a lab names a data set by its name only")
            homes.setdefault(name, where)
            faults += [f"{where}: {f}" for f in check_folder(os.path.join(root, where))]
    return faults, len(homes)


def write_sums(folder):
    path = os.path.join(folder, "SHA256SUMS")
    old = sums(read(path))[0] if os.path.isfile(path) else {}
    lines = [f"{h}  {n}" for n, h in old.items() if "/" not in n]
    lines += [f"{sha256(os.path.join(folder, n))}  {n}" for n in kept(folder)]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check the data folders.")
    parser.add_argument("--root", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    parser.add_argument("--sums", nargs="+", metavar="FOLDER", help="write SHA256SUMS of these folders again")
    args = parser.parse_args(argv)
    if args.sums:
        for folder in args.sums:
            write_sums(folder)
        return 0
    faults, n = check(args.root)
    for f in faults:
        print(f, file=sys.stderr)
    print(f"{n} data folder{'s' * (n != 1)}, {len(faults)} fault{'s' * (len(faults) != 1)}")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
