#!/usr/bin/env python3
"""What four papers print about the tests of their methods, and the numbers that Chapter 13 makes from it.

usage:
  python3 -I fetch.py --check   check the tables by themselves, without the network
  python3 -I fetch.py FOLDER    compare them with the pages that you have saved in this folder, as text or as HTML, from
  https://pmc.ncbi.nlm.nih.gov/articles/ with the names PMC12423835, PMC12903793, PMC11048749 and PMC12248710
"""

import csv
import re
import sys
from itertools import combinations
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent / "extract"
PAGES = {
    "seven-changes.csv": "PMC12423835",
    "forty-two-tests.csv": "PMC12423835",
    "known-amounts.csv": "PMC12423835",
    "column-test.csv": "PMC12903793",
}
PAPERS = {"ayakdas2025": "PMC12248710", "kalisz2024": "PMC11048749"}


def table(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def numbers(name):
    if name == "seven-changes.csv":
        return [v for r in table(name) for v in (r["usual"], r["changed"])]
    return [v for r in table(name) for v in list(r.values())[1:] if v]


def main():
    plan = [[1 if r[f"run{k}"] == "+" else -1 for k in range(1, 9)] for r in table("seven-changes.csv")]
    assert all(sum(row) == 0 for row in plan), "a change that is not four against four"
    assert all(sum(a * b for a, b in zip(p, q, strict=True)) == 0 for p, q in combinations(plan, 2)), "two changes go together"
    tests = [float(v) for v in numbers("forty-two-tests.csv")]
    assert (len(tests), sorted(v for v in tests if v < 0.05)) == (42, [0.0127, 0.0317])
    assert (round(42 * 0.05, 1), round(1 - 0.95**42, 2)) == (2.1, 0.88)
    drinks = {d: [r for r in table("known-amounts.csv") if r["drink"] == d] for d in ("roasted coffee", "raw coffee")}
    for rows in drinks.values():
        for r in rows:
            assert abs(100 * float(r["found_ug_per_ml"]) / float(r["added_ug_per_ml"]) - float(r["recovery_percent"])) < 0.2, r
    assert [round(mean(float(r["recovery_percent"]) for r in rows), 1) for rows in drinks.values()] == [93.4, 97.1]
    print("the tables are whole, and the numbers of the book follow from them")
    if sys.argv[1:] in ([], ["--check"]):
        return 0
    faults = 0
    pages = {}
    for p in Path(sys.argv[1]).iterdir():
        if p.stem in {*PAGES.values(), *PAPERS.values()}:
            pages[p.stem] = re.sub(r"<[^>]+>", " ", p.read_text(encoding="utf-8", errors="replace"))
    wanted = [(PAGES[n], v) for n in PAGES for v in numbers(n) if re.match(r"[\d.]+$", v)]
    wanted += [(PAPERS[r["paper"]], r["value"]) for r in table("two-tea-papers.csv") if r["value"]]
    for page, v in wanted:
        if page in pages and not re.search(rf"(?<![\d.]){re.escape(v)}", pages[page]):
            print(f"{page}: {v} is not on the page")
            faults += 1
    print(f"compared with {len(pages)} pages, {faults} faults")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
