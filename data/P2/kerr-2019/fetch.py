"""Fetch the source of the data set kerr-2019 and check the numbers.

R. Kerr, W. M. Thomson and D. J. Smith, "Mathematical modelling of the vitamin C clock reaction", Royal Society Open
Science 6, 181367 (2019), doi:10.1098/rsos.181367, licence CC BY 4.0.

usage:
  python3 -I fetch.py DIR       download the text of the paper to DIR, read Table 1, compare it with the extract, then check
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write extract/switch-times.csv from the table

The address is the open text of the article at Europe PMC (PMC6502385), as XML. Date of the first download: 2026-12-22.

The checks: the concentrations follow from the recipe of the paper, the means and errors follow from the two repeats, and
the times follow the formula of the paper, t = c0/(k0 m0^2), with a constant k0 near 0.57 L/(mol s).
"""

import csv
import hashlib
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET

URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6502385/fullTextXML"
XML = "PMC6502385.xml"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "switch-times.csv")
HEAD = "part,water_mL,stock_mol_per_L,lugol_mL,c0_mol_per_L,m0_mol_per_L,t1_s,t2_s,mean_s,u_mean_s"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read_table(path):
    """Table 1 of the paper as the text of the extract. Part 1 is (a) of the table, and part 2 is (b)."""
    table = ET.parse(path).getroot().find(".//table-wrap[@id='RSOS181367TB1']")
    lines, part = [HEAD], 0
    for row in table.iter("tr"):
        cells = ["".join(c.itertext()).strip() for c in row.findall("td")]
        if len(cells) == 1:
            part += 1
        elif len(cells) == 6:
            t1, t2 = re.fullmatch(r"\((\S+), (\S+)\)", cells[5]).groups()
            mean, u = (float(t1) + float(t2)) / 2, abs(float(t1) - float(t2)) / 2
            lines.append(",".join([str(part), *cells[:5], t1, t2, f"{mean:.2f}", f"{u:.2f}"]))
    return "\n".join(lines) + "\n"


def check():
    with open(OUT, encoding="utf-8") as f:
        rows = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]
    if len(rows) != 10:
        fault(f"{len(rows)} rows, want 10")
    lugol = None
    top = bottom = 0.0
    for i, r in enumerate(rows, 1):
        # 5 mL of the stock, the Lugol's iodine, 15 mL of peroxide and 120 mL of water
        volume = 140 + r["lugol_mL"]
        c0 = r["stock_mol_per_L"] * 5 / volume
        if abs(c0 / r["c0_mol_per_L"] - 1) > 0.001:
            fault(f"row {i}: the recipe gives c0 = {c0:.6f}")
        stock = r["m0_mol_per_L"] * volume / r["lugol_mL"]
        lugol = lugol or stock
        if abs(stock / lugol - 1) > 0.001:
            fault(f"row {i}: the Lugol's iodine has {stock:.5f} mol/L of iodine atoms and not {lugol:.5f}")
        if abs((r["t1_s"] + r["t2_s"]) / 2 - r["mean_s"]) > 0.0051 or abs(abs(r["t1_s"] - r["t2_s"]) / 2 - r["u_mean_s"]) > 0.0051:
            fault(f"row {i}: the mean or its error does not follow from the repeats")
        if (r["part"], r["lugol_mL"]) != (2, 5):              # the mixture that is in both parts counts once
            x = r["c0_mol_per_L"] / r["m0_mol_per_L"] ** 2
            top, bottom = top + x * r["mean_s"], bottom + x * x
    k0 = bottom / top
    if not 0.52 < k0 < 0.62:
        fault(f"the times give k0 = {k0:.3f} L/(mol s), and the paper has 0.57")
    print(f"{len(rows)} rows; the line t = c0/(k0 m0^2) through the origin gives k0 = {k0:.2f} L/(mol s)")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, XML)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if got != want.get(XML):
        print("note: the XML is not the file of 2026-12-22 (Europe PMC makes it again from time to time); the table counts")
    text = read_table(path)
    if write:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text)
    with open(OUT, encoding="utf-8") as f:
        if f.read() != text:
            fault("the extract is not Table 1 of the paper")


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
