"""Two days of glucose from the open data of Hall and colleagues 2018: make extract/days.csv and find the numbers that the book uses.

usage:
  python3 -I fetch.py DIR           download the table to DIR, make the extract again and compare it with that of extract/
  python3 -I fetch.py --write DIR   the same, and write the extract
  python3 -I fetch.py --check       check the numbers only, without the network
"""

import csv
import gzip
import io
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://journals.plos.org/plosbiology/article/file?type=supplementary&id=10.1371/journal.pbio.2005143.s010"
RAW = "s010.txt.gz"
CURVES = {"A": ("2133-032", "2017-05-22"), "B": ("2133-003", "2016-09-08")}
FACTOR = 18.016                                               # mg/dL for one mmol/L of glucose

faults = []


def table(folder):
    """The two days as text: curve, minute after midnight on the display, mg/dL."""
    with gzip.open(os.path.join(folder, RAW), "rt", encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()[1:]
    text = io.StringIO()
    w = csv.writer(text, lineterminator="\n")
    w.writerow(("curve", "minute", "glucose_mg_per_dl"))
    for name, (who, day) in CURVES.items():
        for line in lines:
            part = [x.strip('"') for x in line.split("\t")]
            if len(part) > 2 and part[2] == who and part[0][:10] == day:
                w.writerow((name, int(part[0][11:13]) * 60 + int(part[0][14:16]), part[1]))
    return text.getvalue()


def days():
    """The extract as {curve: [(minute, mmol/L)]}."""
    out = {}
    with open(os.path.join(HERE, "extract", "days.csv"), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out.setdefault(r["curve"], []).append((int(r["minute"]), float(r["glucose_mg_per_dl"]) / FACTOR))
    return out


def mean(curve, a, b):
    part = [y for t, y in curve if a <= t < b]
    return sum(part) / len(part)


def steepest(curve, sign, first=0):
    """Largest change in half an hour (six steps of five minutes): change in mmol/L and the minute at which it begins."""
    return max(((sign * (q[1] - p[1])), p[0]) for p, q in zip(curve, curve[6:]) if p[0] >= first and q[0] - p[0] <= 31)


def same(words, got, book, slack=0.006):
    print(f"{words}: {got:.3f}")
    if abs(got - book) > slack:
        faults.append(words)
        print("fault: the book says", book)


def check():
    d = days()
    for name in "AB":
        same(f"{name}: number of values", len(d[name]), 287)
    same("A: mean of the first hour", mean(d["A"], 0, 60), 4.46)
    same("A: mean of the sixth hour", mean(d["A"], 300, 360), 4.25)
    same("B: mean of the first hour", mean(d["B"], 0, 60), 5.44)
    same("B: mean of the sixth hour", mean(d["B"], 300, 360), 5.06)
    same("A: highest value", max(y for _, y in d["A"]), 8.16)
    same("B: highest value", max(y for _, y in d["B"]), 8.44)
    for name, sign, book in (("A", 1, 2.44), ("A", -1, 1.94), ("B", 1, 3.22), ("B", -1, 2.39)):
        got, at = steepest(d[name], sign)
        same(f"{name}: steepest {'rise' if sign > 0 else 'fall'} in 30 minutes, from {at // 60}:{at % 60:02d}", got, book)


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or args[0].startswith("--") and args[0] != "--check":
        print(__doc__)
        return 2
    if args[0] != "--check":
        path = os.path.join(args[0], RAW)
        if not os.path.exists(path):
            request = urllib.request.Request(URL, headers={"User-Agent": "textbook-check/1.0"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        text, mine = table(args[0]), os.path.join(HERE, "extract", "days.csv")
        if write:
            with open(mine, "w", encoding="utf-8", newline="") as f:
                f.write(text)
        with open(mine, encoding="utf-8", newline="") as f:
            if f.read() != text:
                faults.append("extract")
                print("fault: days.csv is not what the table gives")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
