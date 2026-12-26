#!/usr/bin/env python3
"""Eight limits for drinking water: get the page of the agency and compare its numbers with extract/limits.csv.

usage:
  python fetch.py --check     check the form of the file, without the network
  python fetch.py             get the page and compare
  python fetch.py FILE.html   compare with a page that is there already
"""

import csv
import html.parser
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://www.epa.gov/ground-water-and-drinking-water/national-primary-drinking-water-regulations"


class Rows(html.parser.HTMLParser):
    """The cells of all tables, row by row."""

    def __init__(self):
        super().__init__()
        self.row = self.cell = None
        self.rows = []

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.cell = []

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self.cell is not None:
            self.row.append(" ".join("".join(self.cell).split()))
            self.cell = None
        elif tag == "tr" and self.row:
            self.rows.append(self.row)
            self.row = None

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)


def text():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            return f.read()
    ask = urllib.request.Request(URL, headers={"User-Agent": "handbook-check/1.0"})
    with urllib.request.urlopen(ask, timeout=60) as r:
        return r.read().decode("utf-8")


def check(lines):
    """Count the faults of form: eight lines, two kinds, and each number a mass above zero."""
    faults = [] if len(lines) == 8 else [f"{len(lines)} lines, and there are eight"]
    for line in lines:
        if line["kind"] not in ("limit", "action level"):
            faults.append(f"{line['substance']}: the kind {line['kind']}")
        if not 0 < float(line["mg_per_litre"]) <= 10:
            faults.append(f"{line['substance']}: the number {line['mg_per_litre']}")
    print("\n".join("fault: " + x for x in faults) or "ok    eight lines")
    return 1 if faults else 0


def main():
    with open(os.path.join(HERE, "extract", "limits.csv"), newline="", encoding="utf-8") as f:
        lines = list(csv.DictReader(f))
    if "--check" in sys.argv:
        return check(lines)
    page = Rows()
    page.feed(text())
    faults = 0
    for line in lines:
        row = next((r for r in page.rows if len(r) > 2 and r[0].lower().startswith(line["substance"])), None)
        cell = row[2] if row else ""
        m = re.search(r"Action Level=([\d.]+)", cell) if line["kind"] == "action level" else re.match(r"[\d.]+", cell)
        there = m[m.lastindex or 0] if m else None
        same = there == line["mg_per_litre"]
        faults += not same
        print(f"{'ok   ' if same else 'fault'} {line['substance']}: the file has {line['mg_per_litre']}, the page has {there}")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
