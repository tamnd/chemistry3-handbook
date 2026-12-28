#!/usr/bin/env python3
"""Lead in the petrol of the United States: what went in, and what the rules allowed.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the report and the three press releases into DIR, look for each number, then check

The second needs the program pdftotext (poppler). The extract was typed by hand.
Sources: U.S. Geological Survey, Open-File Report 2006-1025, Table 3, and three press releases of the Environmental Protection Agency.
Date of the first download: 2026-12-27.
"""

import csv
import hashlib
import html
import os
import re
import subprocess
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REPORT = "https://pubs.usgs.gov/of/2006/1025/2006-1025.pdf"
EPA = "https://www.epa.gov/archive/epa/aboutepa/"
# what must stand in the text of each press release, with one space for each gap
PHRASES = {
    "epa-requires-phase-out-lead-all-grades-gasoline.html": [
        "1.7 grams per gallon (gpg) by July 1, 1975", "1.2 grams per gallon by July 1, 1976", "0.9 grams per gallon by July 1, 1977",
        "0.6 grams per gallon by July 1, 1978",
    ],
    "epa-sets-new-limits-lead-gasoline.html": ["0.50 grams per leaded gallon, effective July 1, 1985", "starting Jan. 1, 1986", "0.10 grams per gallon"],
    "epa-takes-final-step-phaseout-leaded-gasoline.html": ["about 200,000 tons of lead a year", "less than 2,000 tons of lead per year", "Effective January 1, 1996"],
}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def when(points, level):
    """The year in which straight lines through the points fall to the level."""
    for (a, p), (b, q) in zip(points, points[1:]):
        if p >= level >= q:
            return a + (b - a) * (p - level) / (p - q)
    return None


def check():
    use = rows("lead-use.csv")
    petrol = [(int(r["year"]), float(r["petrol_t"])) for r in use if r["petrol_t"]]
    if any(q >= p for (_, p), (_, q) in zip(petrol, petrol[1:])):
        fault("the lead in petrol does not fall all the time")
    start = petrol[0][1]
    for name, part, want in (("half", 2, 1982.0), ("quarter", 4, 1984.9), ("eighth", 8, 1988.7)):
        year = when(petrol, start / part)
        print(f"{name}: {year:.1f}")
        if abs(year - want) > 0.05:
            fault(f"{name}: the book has {want}")
    area = sum((b - a) * (p + q) / 2 for (a, p), (b, q) in zip(petrol, petrol[1:]))
    print(f"from 1975 to 1990: {area / 1e6:.2f} million tonnes")
    if abs(area - 1.3825e6) > 1:
        fault("the area under the lines")
    limit = [float(r["grams_per_gallon"]) for r in rows("limits.csv")]
    if limit != sorted(limit, reverse=True):
        fault("the limits do not fall")


def get(url, path):
    if not os.path.exists(path):
        request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        return f.read()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    path = os.path.join(out, "2006-1025.pdf")
    if hashlib.sha256(get(REPORT, path)).hexdigest() != want.get("2006-1025.pdf"):
        fault("2006-1025.pdf is not the file that we read")
    text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace")
    for r in rows("lead-use.csv"):
        numbers = [f"{int(r[k]):,}" if r[k] else "NA" for k in ("petrol_t", "batteries_t")]
        if not re.search(r["year"] + r" .*" + numbers[0] + r"\s+" + numbers[1], text):
            fault(f"not found in Table 3: {r['year']} {numbers}")
    for name, phrases in PHRASES.items():
        page = get(EPA + name, os.path.join(out, name)).decode("utf-8", "replace")
        page = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page)))
        for phrase in phrases:
            if phrase not in page:
                fault(f"{name}: not found: {phrase}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
