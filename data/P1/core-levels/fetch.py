"""Fetch the source of the data set core-levels and check the numbers.

Gwyn P. Williams, "Electron Binding Energies", X-Ray Data Booklet, Section 1.1, Table 1-1, Center for X-ray Optics,
Lawrence Berkeley National Laboratory. The extract has the elements 1 to 20 only.

usage:
  python3 -I fetch.py DIR           download the page of the table to DIR, read the elements 1 to 20, and compare
  python3 -I fetch.py --write DIR   the same, and write extract/core-levels.csv
  python3 -I fetch.py --check       check the numbers only, without the network

Date of the first download: 2026-12-22.

The checks compare the table with facts that are not in it. The gap between 2p1/2 and 1s is the energy of the strongest X-ray
line, and Moseley's law says that its root grows by equal steps. For the noble gases neon and argon, the last level must be the
first ionization energy, 21.56 and 15.76 eV, which spectra give (NIST Atomic Spectra Database).
"""

import csv
import hashlib
import html
import math
import os
import re
import sys
import urllib.request

URL = "https://xdb.lbl.gov/Section1/Table_1-1a.htm"
PAGE = "Table_1-1a.htm"
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "core-levels.csv")
HEAD = ["Z", "symbol", "1s_eV", "2s_eV", "2p1_eV", "2p3_eV", "3s_eV", "3p1_eV", "3p3_eV"]
LAST = 20

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        fault(f"{what}: {got:.6g}, want {want:.6g} within {tol:g}")


def read_page(path):
    """The rows of the elements 1 to 20 as the text of the extract. An empty cell is nan. The marks behind a number say
    from which of three papers it is; they are left out."""
    with open(path, encoding="cp1252", errors="replace") as f:
        page = f.read()
    lines = [",".join(HEAD)]
    for row in re.findall(r"<tr\b.*?</tr>", page, re.S | re.I):
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<td\b.*?</td>", row, re.S | re.I)]
        m = re.fullmatch(r"(\d+)\s+([A-Z][a-z]?)", cells[0]) if cells else None
        if m and int(m[1]) <= LAST:
            found = [re.match(r"\d+(\.\d+)?", c) for c in cells[1:8]]
            lines.append(",".join([m[1], m[2]] + [n[0] if n else "nan" for n in found]))
    return "\n".join(lines) + "\n"


def check(path):
    with open(path, encoding="utf-8") as f:
        rows = [{k: v if k == "symbol" else float(v) for k, v in r.items()} for r in csv.DictReader(f)]
    if [int(r["Z"]) for r in rows] != list(range(1, LAST + 1)):
        fault("the elements 1 to 20 are not all there")
        return
    at = {r["symbol"]: r for r in rows}
    for name in HEAD[2:]:                               # one ridge sinks from element to element
        held = [r[name] for r in rows if not math.isnan(r[name])]
        if held != sorted(held):
            fault(f"{name} does not grow with Z")
    for r in rows:                                      # the shells keep their order
        held = [r[k] for k in HEAD[2:] if not math.isnan(r[k])]
        if any(b > a + 0.2 for a, b in zip(held, held[1:])):
            fault(f"the levels of {r['symbol']} are not in order")
    near("the last level of neon", at["Ne"]["2p3_eV"], 21.56, 0.1)
    near("the last level of argon", at["Ar"]["3p3_eV"], 15.76, 0.1)
    root = [math.sqrt((r["1s_eV"] - r["2p3_eV"]) / 10.204) for r in rows if r["Z"] > 9]      # 10.204 eV: 1s to 2p in hydrogen
    for a, b in zip(root, root[1:]):
        near("the step of Moseley's law", b - a, 1.0, 0.03)
    print(f"{len(rows)} elements; the root of the X-ray line grows by {(root[-1] - root[0]) / (len(root) - 1):.3f} for each proton")


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        os.makedirs(args[0], exist_ok=True)
        path = os.path.join(args[0], PAGE)
        with urllib.request.urlopen(URL, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
        with open(path, "rb") as f:
            got = hashlib.sha256(f.read()).hexdigest()
        with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
            if f"{got}  {PAGE}" not in f.read():
                print(f"note: the page has the checksum {got}, and SHA256SUMS has another one")
        text = read_page(path)
        if write:
            os.makedirs(os.path.dirname(OUT), exist_ok=True)
            with open(OUT, "w", encoding="utf-8") as f:
                f.write(text)
        with open(OUT, encoding="utf-8") as f:
            if f.read() != text:
                fault("the page and the extract differ")
    check(OUT)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
