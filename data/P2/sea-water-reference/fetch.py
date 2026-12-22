"""Fetch the source of the data set sea-water-reference and check the numbers.

IOC, SCOR and IAPSO, "The international thermodynamic equation of seawater - 2010: Calculation and use of thermodynamic
properties", Intergovernmental Oceanographic Commission, Manuals and Guides No. 56, UNESCO (2010), Table D.3, page 144.
The table is the Reference Composition of Millero, Feistel, Wright and McDougall (2008), doi:10.1016/j.dsr.2007.10.001.

usage:
  python3 -I fetch.py DIR       download the manual to DIR, read Table D.3, compare it with the extract, then check
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write extract/composition.csv from the table

The program reads the table with pdftotext (poppler). Date of the first download: 2026-12-22.
"""

import csv
import hashlib
import os
import re
import subprocess
import sys
import urllib.request

URL = "https://www.teos-10.org/pubs/TEOS-10_Manual.pdf"
PDF, PAGE = "TEOS-10_Manual.pdf", "154"      # the page of the file; the page that it prints is 144
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "composition.csv")
SALT = 35.16504      # g of sea salt in 1 kg of sea water of the Practical Salinity 35, exact by definition (Table D.4)
MASS = 31.4038218    # g/mol, the molar mass of sea salt (Table D.4)
SOLUTES = ["Na+", "Mg^2+", "Ca^2+", "K+", "Sr^2+", "Cl-", "SO4^2-", "HCO3-", "Br-", "CO3^2-", "B(OH)4-", "F-", "OH-", "B(OH)3", "CO2"]
HEAD = "solute,charge,molar_mass_g_per_mol,x_1e-7,mass_fraction"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read_table(path):
    """Table D.3 as the text of the extract. The names of the solutes are above, because the signs are set in pieces."""
    text = subprocess.run(["pdftotext", "-f", PAGE, "-l", PAGE, "-layout", path, "-"], capture_output=True, text=True, check=True).stdout
    row = re.compile(r"\s([+\u2013]?\d)\s+(\d+\.\d[\d ]*)\(\d+\)\s+(\d+)\s+(\u2013?\d+)\s+(0\.\d{7})\s*$")
    lines = [HEAD]
    for line in text.splitlines():
        m = row.search(line)
        if m:
            charge, mass, x, xz, w = (g.replace("\u2013", "-").replace(" ", "").lstrip("+") for g in m.groups())
            if int(charge) * int(x) != int(xz):
                fault(f"X times Z is not {xz} in the line {line!r}")
            lines.append(",".join([SOLUTES[len(lines) - 1], charge, mass, x, w]))
    if len(lines) != 1 + len(SOLUTES):
        fault(f"the page has {len(lines) - 1} rows and not {len(SOLUTES)}")
    return "\n".join(lines) + "\n"


def check():
    with open(OUT, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if [r["solute"] for r in rows] != SOLUTES:
        fault("the solutes are not those of the table")
    x = [int(r["x_1e-7"]) for r in rows]
    z = [int(r["charge"]) for r in rows]
    m = [float(r["molar_mass_g_per_mol"]) for r in rows]
    if sum(x) != 10_000_000:
        fault(f"the mole fractions add up to {sum(x)}")
    plus = sum(a * b for a, b in zip(x, z) if b > 0)
    minus = -sum(a * b for a, b in zip(x, z) if b < 0)
    if plus != minus:
        fault(f"the charges are {plus} and {minus}")
    total = sum(a * b for a, b in zip(x, m)) * 1e-7
    if abs(total - MASS) > 2e-6:
        fault(f"the molar mass of the salt is {total:.7f} g/mol")
    for r, a, b in zip(rows, x, m):
        if abs(a * b * 1e-7 / total - float(r["mass_fraction"])) > 0.6e-7:
            fault(f"{r['solute']}: the mass fraction does not follow from the mole fraction")
    scale = 1e-7 * SALT / MASS * 1000        # mmol in 1 kg of sea water
    print(f"{len(rows)} solutes; in 1 kg of sea water of salinity 35 there are {plus * scale:.1f} mmol of charge of each sign")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if got != want.get(PDF):
        print("note: the manual is not the file of 2026-12-22; the table counts")
    text = read_table(path)
    if write:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text)
    with open(OUT, encoding="utf-8") as f:
        if f.read() != text:
            fault("the extract is not Table D.3 of the manual")


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
