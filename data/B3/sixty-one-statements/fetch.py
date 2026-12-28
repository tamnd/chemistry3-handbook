"""Sixty-one statements on changes in the germ line of people, 2015 to 2018, as Brokowski 2018 compares them.

usage:
  python3 -I fetch.py --check   check the table, without the network
  python3 -I fetch.py FOLDER    get the page of the article into FOLDER and compare its Table 1 with ours
"""

import collections
import csv
import hashlib
import html.parser
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC6694771/"
QUESTIONS = ("separates_laboratory_and_use", "temporary_ban", "not_allowed_now", "technical_worries", "safety_worries", "no_enhancement_now", "consent_is_difficult", "asks_for_public_input", "asks_for_broad_agreement")
YES = (55, 9, 40, 51, 57, 15, 13, 48, 5)
NO = (0, 3, 3, 0, 0, 0, 0, 0, 1)
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table():
    with open(os.path.join(HERE, "extract", "statements.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table()
    if [int(r["number"]) for r in rows] != list(range(1, 62)):
        fault("the statements are not numbered from 1 to 61")
    for name, yes, no in zip(QUESTIONS, YES, NO, strict=True):
        n = collections.Counter(r[name] for r in rows)
        if (n["+"], n["-"], n["0"]) != (yes, no, 61 - yes - no):
            fault(f"{name}: the counts are {dict(n)}")
    years = collections.Counter(r["year"] for r in rows)
    if years != {"2015": 20, "2016": 16, "2017": 22, "2018": 3}:
        fault(f"the years are {dict(years)}")
    print(f"{len(rows)} statements, {len({r['region'] for r in rows})} regions; not allowed now: {YES[2]} yes, {NO[2]} no, {61 - YES[2] - NO[2]} open")


class Cells(html.parser.HTMLParser):
    """The rows of all tables of a page as lists of texts."""

    def __init__(self):
        super().__init__()
        self.rows, self.inside = [], False

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.rows.append([])
        elif tag in ("td", "th") and self.rows:
            self.rows[-1].append("")
            self.inside = True

    def handle_endtag(self, tag):
        if tag in ("td", "th"):
            self.inside = False

    def handle_data(self, text):
        if self.inside:
            self.rows[-1][-1] += text


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "article.html")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as page, open(path, "wb") as f:
            f.write(page.read())
    page = Cells()
    with open(path, encoding="utf-8") as f:
        page.feed(f.read())
    theirs = [[a.strip().replace("\u2212", "-") for a in row[-9:]] for row in page.rows if len(row) == 13]
    theirs = [row for row in theirs if set(row) <= {"+", "-", "0"}]
    ours = [[r[name] for name in QUESTIONS] for r in table()]
    print(f"{len(theirs)} rows in the article, {len(ours)} in our table")
    if theirs != ours:
        fault("the table is not that of the article")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        for digest, name in (line.split() for line in f if line.strip()):
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != digest:
                    fault(name + " is not the file that we made")
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
