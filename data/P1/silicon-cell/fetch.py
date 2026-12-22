"""Fetch the sources of the data set silicon-cell and check the numbers.

Y. Azuma and co-authors, "Improved measurement results for the Avogadro constant using a 28Si-enriched crystal",
Metrologia 52, 360 (2015), doi:10.1088/0026-1394/52/2/360, arXiv:1512.05642. The tables of recommended values of CODATA
for 1998 to 2022, on the pages of NIST. The abstract of B. Andreas and co-authors, Physical Review Letters 106, 030801
(2011), arXiv:1010.2317.

usage:
  python3 -I fetch.py DIR           download the sources to DIR, read them, and compare with the files of extract/
  python3 -I fetch.py --write DIR   the same, and write the files of extract/
  python3 -I fetch.py --check       check the numbers only, without the network

Date of the first download: 2026-12-22. The program needs pdftotext. It waits 15 seconds between two pages of arXiv.

The checks do the work of the lab: the density is the mass divided by the volume, eight atoms in each cell give the
printed number for both spheres, and the parts of the budget make the printed total.
"""

import csv
import hashlib
import io
import math
import os
import re
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER, PAGE = "1512.05642.pdf", "1010.2317.html"
YEARS = (1998, 2002, 2006, 2010, 2014, 2018)
SOURCES = {PAPER: "https://arxiv.org/pdf/1512.05642", PAGE: "https://arxiv.org/abs/1010.2317",
           "allascii.txt": "https://physics.nist.gov/cuu/Constants/Table/allascii.txt"}
SOURCES |= {f"allascii_{y}.txt": f"https://physics.nist.gov/cuu/Constants/ArchiveASCII/allascii_{y}.txt" for y in YEARS}
CHANGES = {PAGE}                                          # the page of the abstract is made new at each visit
ROWS = ("M", "a", "V", "m", "rho", "N_A")
UNITS = ("g/mol", "pm", "cm3", "g", "kg/m3", "1e23/mol")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        fault(f"{what}: {got:.10g}, want {want:.10g} within {tol:g}")


def split(text):
    """'543.099 6219(10)' gives ('543.0996219', '0.0000010'): the value and its standard uncertainty."""
    value, last = re.fullmatch(r"([\d. ]+)\((\d+)\)", text.strip()).groups()
    value = value.replace(" ", "")
    places = len(value.split(".")[1])
    return value, f"{int(last) / 10 ** places:.{places}f}"


def table(header, rows):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return out.getvalue()


def read_paper(path):
    text = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, check=True).stdout
    part = text[text.index("Table 12. NA determination"):text.index("The new NA determinations")]
    pairs = re.findall(r"(\d+\.\d+(?: \d+)*\(\d+\)) {2,}(\d+\.\d+(?: \d+)*\(\d+\))", part)
    spheres = [(q, u, *split(x), *split(y)) for q, u, (x, y) in zip(ROWS, UNITS, pairs, strict=True)]
    part = text[text.index("Table 13. The uncertainty budget"):text.index("Table 14. Value")]
    budget = [(n.strip(), r, s) for n, r, s in re.findall(r"^ +([A-Z][A-Za-z ]+?)(?: \(\w+\))? {2,}(\d+) +(\d+)$", part, re.M)]
    return (table(["quantity", "unit", "S5c", "u_S5c", "S8c", "u_S8c"], spheres),
            table(["part", "relative_uncertainty_1e-9", "share_percent"], budget))


def constant(path, name):
    """One line of a table of CODATA as (value, uncertainty) without the power of ten; an exact value has 0."""
    with open(path, encoding="latin-1") as f:
        line = next(x for x in f if x.startswith((name, " " + name)))
    rest = re.split(r"\s{2,}", line.strip())[1:]
    if "(" in rest[0]:
        return split(rest[0].split(" e")[0])
    value = rest[0].split(" e")[0].replace(" ", "")
    return value, "0" if "exact" in rest[1] else rest[1].split(" e")[0].replace(" ", "")


def read_constants(folder):
    rows = [(y, *constant(os.path.join(folder, f"allascii_{y}.txt"), "Avogadro constant"), "CODATA") for y in YEARS]
    with open(os.path.join(folder, PAGE), encoding="utf-8") as f:
        value, last = re.search(r"(6\.\d+)\((\d+)\) x 10\^23 mol", f.read()).groups()
    rows.append((2011, *split(f"{value}({last})"), "crystal"))
    now = os.path.join(folder, "allascii.txt")
    today = [("a", "1e-10 m", *constant(now, "lattice parameter of silicon")),
             ("V_m", "1e-5 m3/mol", *constant(now, "molar volume of silicon"))]
    return rows, table(["quantity", "unit", "value", "u"], today)


def files(folder):
    spheres, budget = read_paper(os.path.join(folder, PAPER))
    rows, today = read_constants(folder)
    both = [r for r in csv.DictReader(io.StringIO(spheres)) if r["quantity"] == "N_A"][0]
    mean = (float(both["S5c"]) + float(both["S8c"])) / 2
    rows.append((2015, f"{mean:.8f}", "0.00000012", "crystal"))      # the mean and its uncertainty: equation (5)
    return {"two-spheres.csv": spheres, "budget-s5c.csv": budget, "codata-2022.csv": today,
            "values.csv": table(["year", "N_A_1e23", "u", "how"], sorted(rows))}


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    q = {r["quantity"]: r for r in rows("two-spheres.csv")}
    if tuple(q) != ROWS:
        fault(f"the quantities are {tuple(q)}")
    got = {}
    for s in ("S5c", "S8c"):
        v = {k: float(q[k][s]) for k in ROWS}
        near(f"density of {s}", v["m"] / v["V"] * 1000, v["rho"], 2e-6)
        got[s] = 8 * v["M"] / (v["rho"] * 1e-3 * (v["a"] * 1e-10) ** 3) / 1e23
        near(f"N_A of {s}", got[s], v["N_A"], 0.6e-8)
    b = {r["part"]: float(r["relative_uncertainty_1e-9"]) for r in rows("budget-s5c.csv")}
    total = b.pop("Total")
    near("total of the budget", math.sqrt(sum(x * x for x in b.values())), total, 0.5)
    c = {r["quantity"]: r for r in rows("codata-2022.csv")}
    a, vm = float(c["a"]["value"]), float(c["V_m"]["value"])
    near("8 V_m/a^3 of CODATA 2022", 8 * vm / a ** 3 * 100, 6.02214076, 1e-8)
    near("uncertainty of V_m from a", 3 * float(c["a"]["u"]) / a, float(c["V_m"]["u"]) / vm, 1e-9)
    v = {r["year"]: float(r["N_A_1e23"]) for r in rows("values.csv")}
    if len(v) != 8 or v["2018"] != 6.02214076:
        fault("the eight values are not complete")
    print(f"eight atoms in a cell: S5c {got['S5c']:.8f}, S8c {got['S8c']:.8f}, mean {sum(got.values()) / 2:.8f} e23; "
          f"budget {math.sqrt(sum(x * x for x in b.values())):.1f}e-9")


def fetch(folder, write):
    os.makedirs(folder, exist_ok=True)
    for name, url in SOURCES.items():
        path = os.path.join(folder, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
            if "arxiv" in url:
                time.sleep(15)
    new = files(folder)
    if write:
        for name, text in new.items():
            with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                f.write(text)
        return
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name in SOURCES.keys() - CHANGES:
        with open(os.path.join(folder, name), "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file that was read for this data set")
    for name, text in new.items():
        with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
            if f.read() != text:
                fault(f"extract/{name} is not what the sources say; run fetch.py --write DIR")


def main(args):
    write = args[:1] == ["--write"]
    if args != ["--check"]:
        if len(args) != 1 + write:
            print(__doc__)
            return 2
        fetch(args[-1], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
