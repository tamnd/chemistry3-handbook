"""Fetch the sources of the data set triangle-30 and check the numbers.

Electronegativities: S. S. Batsanov, Molecules 27, 8215 (2022), Table 1, doi:10.3390/molecules27238215, and
C. Tantardini and A. R. Oganov, Nature Communications 12, 2087 (2021), Figure 1, doi:10.1038/s41467-021-22429-0.
Band gaps: W. H. Strehlow and E. L. Cook, Journal of Physical and Chemical Reference Data 2, 163 (1973),
doi:10.1063/1.3253115, a compilation of the United States government.

usage:
  python3 -I fetch.py DIR       download the first and the last source to DIR and compare all their values
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-22.

The figure of the second source is a picture. Its values were read by eye, twice, by a program. No script reads them.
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
PAGE = ("PMC9737094.html", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9737094/")
GAPS = ("1.3253115.pdf", "https://srd.nist.gov/jpcrdreprint/1.3253115.pdf")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    elements = {r["symbol"]: (float(r["chi_batsanov"]), float(r["chi_tantardini_oganov"])) for r in rows("elements.csv")}
    substances = rows("substances.csv")
    if (len(elements), len(substances)) != (24, 30):
        fault(f"{len(elements)} elements and {len(substances)} substances, want 24 and 30")
    if {r[k] for r in substances for k in ("first", "second")} != set(elements):
        fault("the elements of the two tables are not the same")
    for r in substances:
        for scale in (0, 1):
            if elements[r["first"]][scale] > elements[r["second"]][scale]:
                fault(f"{r['name']}: the first element must have the lower value")
        if r["gap_eV"] and not 0 < float(r["gap_eV"]) < 15:
            fault(f"{r['name']}: a gap of {r['gap_eV']} eV")
        if r["kind"] == "metal" and r["gap_eV"]:
            fault(f"{r['name']}: a metal with a gap")
    gaps = [r for r in substances if r["gap_eV"]]
    # On both scales the gap follows the higher of the two values. This is the main result of the lab.
    for scale in (0, 1):
        x, y = [elements[r["second"]][scale] for r in gaps], [float(r["gap_eV"]) for r in gaps]
        mx, my = sum(x) / len(x), sum(y) / len(y)
        r = sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** 0.5
        if not 0.88 < r < 0.92:
            fault(f"the correlation of the gap with the higher value is {r:.2f}, want 0.90")
    print(f"{len(elements)} elements on two scales, {len(substances)} substances, {len(gaps)} gaps")


def download(out, name, url):
    path = os.path.join(out, name)
    if not os.path.exists(path):
        request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def compare(out):
    os.makedirs(out, exist_ok=True)
    with open(download(out, *PAGE), encoding="utf-8") as f:
        page = f.read()
    start = page.index("<table", page.index("Ionization electronegativity of free atoms"))
    table = page[start:page.index("</table>", start)]
    values, names = {}, []
    for row in table.split("</tr>"):
        cells = [html.unescape(re.sub("<[^>]+>", "", c)).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)]
        if any(re.fullmatch("[A-Z][a-z]?", c) for c in cells):
            names = cells
        else:
            for name, cell in zip(names, cells):
                values.setdefault(name, []).extend(re.findall(r"\d\.\d\d", cell))
    for r in rows("elements.csv"):
        if r["chi_batsanov"] not in values.get(r["symbol"], []):
            fault(f"{r['symbol']}: the page has {values.get(r['symbol'])}, the extract {r['chi_batsanov']}")

    path = download(out, *GAPS)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[GAPS[0]]:
            fault("the compilation is not the file that was read for this data set")
    text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, check=True).stdout
    text = text[text.index("Energy band gaps in elemental and binary compound semiconductors"):]
    lines = {}
    for m in re.finditer(r"^ *(\d{1,4}) ([A-Z].*)$", text, re.M):
        lines.setdefault(int(m[1]), m[2])                     # the table comes before the numbered list of papers
    for r in rows("substances.csv"):
        if r["entry"]:
            # The text of the old print has some letters in place of digits, and one point is a low line.
            line = lines.get(int(r["entry"]), "").replace("_", ".")
            numbers = [float(n) for n in re.findall(r"(?<![\d.])\d*\.\d*(?=\s)", line) if n != "."]
            if float(r["gap_eV"]) not in numbers or float(r["gap_K"]) not in numbers:
                fault(f"{r['name']}: entry {r['entry']} reads {line!r}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args != ["--check"]:
        compare(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
