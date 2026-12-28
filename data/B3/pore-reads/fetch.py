"""The first 4000 reads of a pore that read the DNA of the phage lambda, laid beside the known text of 48,502 letters.

usage:
  python3 -I fetch.py --check   check the four tables and the numbers of the book, without the network
  python3 -I fetch.py FOLDER    get the run (114 MB) and the text into FOLDER, and make the four tables again;
                                fastq-dump of the sra-toolkit and minimap2 must be there
"""

import csv
import gzip
import hashlib
import math
import os
import re
import subprocess
import sys
import urllib.request
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
RUN, DIGEST = "SRR12602365.sra", "0e0fc29423ac339e2a2c18e8421891624a1e33c951a99052acb50d1fe18a0b02"
RUN_PAGE = "https://sra-pub-run-odp.s3.amazonaws.com/sra/SRR12602365/SRR12602365"
TEXT, TEXT_PAGE = "lambda.fa", "https://www.ebi.ac.uk/ena/browser/api/fasta/J02459.1"
LENGTH, READS = 48502, 4000
FIRST, LAST = 24862, 24901               # the stretch of the lab; its letters 24,878 to 24,885 are eight times A
A, B = 24878, 24885
SPARE = 50                               # a read of the lab begins 50 letters before the stretch or more, and ends as far behind it
STRETCH = "ATACCCATTGCTCACGAAAAAAAATGTCCTTGTCGATATA"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def read(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def unread(reads, times):
    """Groups of reads in the order of the run, each with `times` letters for each letter of the text: the mean unread share."""
    out, seen, letters = [], bytearray(LENGTH), 0
    for r in reads:
        a, b = int(r["first"]) - 1, int(r["last"])
        seen[a:b] = b"\1" * (b - a)
        letters += b - a
        if letters >= times * LENGTH:
            out.append(1 - sum(seen) / LENGTH)
            seen, letters = bytearray(LENGTH), 0
            if len(out) == 40:
                break
    return len(out), sum(out) / len(out)


def check():
    reads, runs, rows, eight = (read(n) for n in ("reads.csv", "runs.csv", "stretch.csv", "eight.csv"))
    total = {k: sum(int(r[k]) for r in reads) for k in ("right", "wrong", "missing", "additional")}
    every = sum(total.values())
    print(f"{len(reads)} reads: " + ", ".join(f"{k} {v} ({100 * v / every:.2f} %)" for k, v in total.items()))
    for r in reads:
        if int(r["last"]) - int(r["first"]) + 1 != int(r["right"]) + int(r["wrong"]) + int(r["missing"]):
            fault(f"read {r['read']} does not add up")
    for a, b in (("letters", "all"), ("missing", "missing"), ("wrong", "wrong")):
        want = total["right"] + total["wrong"] + total["missing"] if b == "all" else total[b]
        if sum(int(r[a]) for r in runs) != want:
            fault(f"the runs and the reads differ in {a}")
    if sum(int(r["run"]) * int(r["places"]) for r in runs) != LENGTH:
        fault("the runs do not have the letters of the text")
    for r in runs:
        print(f"run of {r['run']}: {int(r['missing']) / int(r['letters']):.3f} missing, {int(r['wrong']) / int(r['letters']):.3f} wrong")
    for r in rows:
        if len(re.sub("[a-z]", "", r["row"])) != LAST - FIRST + 1:
            fault(f"row {r['read']} is not as long as the stretch")
    print("eight times A was read as: " + ", ".join(f"{r['answer']}: {r['reads']}" for r in eight))
    for times in (0.5, 1, 2, 3, 5):
        n, share = unread(reads, times)
        print(f"coverage {times}: {n} groups, unread {share:.4f}, exp(-c) {math.exp(-times):.4f}")


def pieces(path):
    """The best place of each read: number, strand, first letter (from 0), end, and the list of the differences."""
    out, met = [], set()
    for line in gzip.open(path, "rt"):
        p = line.rstrip().split("\t")
        if "tp:A:P" not in p or p[0] in met:
            continue
        met.add(p[0])
        marks = next(x[5:] for x in p[12:] if x.startswith("cs:Z:"))
        out.append((int(p[0].split(".")[1]), p[4], int(p[7]), int(p[8]), re.findall(r"([=*+\-])([A-Za-z]+)", marks)))
    return sorted(out)


def cells(marks, first, a, b):
    """What a read says for the letters a to b (from 0, without b): a wrong letter as it was read, "-" for a missing one, and
    additional letters small, before the letter that follows them."""
    out, at = [""] * (b - a), first
    for sign, letters in marks:
        if sign == "+":
            if a < at < b:
                out[at - a] += letters.lower()
            continue
        for k in range(1 if sign == "*" else len(letters)):
            if a <= at < b:
                out[at - a] += {"=": letters[k], "*": letters[-1], "-": "-"}[sign].upper()
            at += 1
    return out


def tables(paf, text):
    """The four tables as lists of rows."""
    deep, wrong, missing = [0] * LENGTH, [0] * LENGTH, [0] * LENGTH
    reads, rows, eight = [["read", "strand", "first", "last", "right", "wrong", "missing", "additional"]], [["read", "strand", "row"]], Counter()
    for number, strand, first, end, marks in pieces(paf):
        n, at = Counter(), first
        for sign, letters in marks:
            k = 1 if sign == "*" else len(letters)
            n[sign] += k
            if sign == "+":
                continue
            for i in range(at, at + k):
                deep[i] += 1
                wrong[i] += sign == "*"
                missing[i] += sign == "-"
            at += k
        if at != end:
            raise ValueError(f"read {number} does not end where it should")
        reads.append([number, strand, first + 1, end, n["="], n["*"], n["-"], n["+"]])
        if first <= FIRST - 1 - SPARE and end >= LAST + SPARE and len(rows) <= 12:
            rows.append([number, strand, "".join(cells(marks, first, FIRST - 1, LAST))])
        if first <= A - 2 - SPARE and end >= B + 1 + SPARE:
            c = cells(marks, first, A - 2, B + 1)
            if c[0][-1:] != text[A - 2] or c[-1][-1:] != text[B]:
                eight["edge wrong"] += 1
                continue
            said = ("".join(c[1:-1]) + c[-1][:-1]).upper().replace("-", "")
            eight[len(said) if set(said) <= {"A"} else "another letter inside"] += 1
    runs = {}
    for m in re.finditer(r"A+|C+|G+|T+", text):
        a, b = m.span()
        x = runs.setdefault(b - a, [b - a, 0, 0, 0, 0])
        for k, v in enumerate((1, sum(deep[a:b]), sum(missing[a:b]), sum(wrong[a:b]))):
            x[k + 1] += v
    order = sorted((k for k in eight if isinstance(k, int))) + sorted(k for k in eight if isinstance(k, str))
    return {"reads.csv": reads, "runs.csv": [["run", "places", "letters", "missing", "wrong"], *(runs[k] for k in sorted(runs))],
            "stretch.csv": rows, "eight.csv": [["answer", "reads"], *([k, eight[k]] for k in order)]}


def get(page, path):
    if not os.path.exists(path):
        request = urllib.request.Request(page, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=600) as answer, open(path, "wb") as f:
            while part := answer.read(1 << 20):
                f.write(part)


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    run, text, letters, paf = (os.path.join(folder, n) for n in (RUN, TEXT, "r4000.fq.gz", "r4000.paf.gz"))
    get(RUN_PAGE, run)
    get(TEXT_PAGE, text)
    with open(run, "rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != DIGEST:
            fault("the run is not the one that we read")
    if not os.path.exists(letters):
        with gzip.open(letters, "wb") as f:
            f.write(subprocess.run(["fastq-dump", "-X", str(READS), "--stdout", run], check=True, capture_output=True).stdout)
    if not os.path.exists(paf):
        with gzip.open(paf, "wb") as f:
            f.write(subprocess.run(["minimap2", "-t", "1", "-c", "--cs=long", "-x", "map-ont", text, letters], check=True, capture_output=True).stdout)
    with open(text, encoding="ascii") as f:
        whole = "".join(line.strip() for line in f if line[0] != ">").upper()
    if len(whole) != LENGTH or whole[FIRST - 1:LAST] != STRETCH:
        fault("the text is not the one that we read")
    for name, rows in tables(paf, whole).items():
        path = os.path.join(HERE, "extract", name)
        new = "".join(",".join(str(v) for v in row) + "\n" for row in rows)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if old is None:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
            print("written: " + name)
        elif old != new:
            fault(name + " is not our table")
    print("compared with the run")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
