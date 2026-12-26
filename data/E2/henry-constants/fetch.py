#!/usr/bin/env python3
"""Constants of Henry's law of 26 substances at 25 degrees Celsius, from the collection of Sander 2023.

usage:
  python3 -I fetch.py --check       check the numbers, without the network
  python3 -I fetch.py DIR           get the paper into DIR, compare its text with the extract, then check
  python3 -I fetch.py --write DIR   the same, and write the extract

The second and the third need the program pdftotext (poppler).
Source: https://doi.org/10.5194/acp-23-10901-2023, licence CC BY 4.0. Date of the first download: 2026-12-24.
"""

import csv
import hashlib
import io
import os
import re
import subprocess
import sys
import urllib.request

NAME = "acp-23-10901-2023.pdf"
URL = "https://acp.copernicus.org/articles/23/10901/2023/" + NAME
HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "extract", "henry.csv")
# our name, formula, CAS number, the reference whose row we take
ROWS = [
    ("helium", "He", "7440-59-7", "Fernández-Prini et al. (2003)"),
    ("sulfur hexafluoride", "SF6", "2551-62-4", "Warneck and Williams (2012)"),
    ("nitrogen", "N2", "7727-37-9", "Burkholder et al. (2019)"),
    ("carbon monoxide", "CO", "630-08-0", "Burkholder et al. (2019)"),
    ("oxygen", "O2", "7782-44-7", "Burkholder et al. (2019)"),
    ("methane", "CH4", "74-82-8", "Burkholder et al. (2019)"),
    ("nitrogen monoxide", "NO", "10102-43-9", "Warneck and Williams (2012)"),
    ("ozone", "O3", "10028-15-6", "Burkholder et al. (2019)"),
    ("dinitrogen monoxide", "N2O", "10024-97-2", "Burkholder et al. (2019)"),
    ("carbon dioxide", "CO2", "124-38-9", "Burkholder et al. (2019)"),
    ("tetrachloroethene", "C2Cl4", "127-18-4", "Schwardt et al. (2021)"),
    ("hydrogen sulfide", "H2S", "7783-06-4", "Burkholder et al. (2019)"),
    ("mercury", "Hg", "7439-97-6", "Burkholder et al. (2019)"),
    ("benzene", "C6H6", "71-43-2", "Schwardt et al. (2021)"),
    ("dimethyl sulfide", "C2H6S", "75-18-3", "Burkholder et al. (2019)"),
    ("hexachlorobenzene", "C6Cl6", "118-74-1", "Brockbank (2013)"),
    ("sulfur dioxide", "SO2", "7446-09-5", "Burkholder et al. (2019)"),
    ("naphthalene", "C10H8", "91-20-3", "Schwardt et al. (2021)"),
    ("propanone", "C3H6O", "67-64-1", "Burkholder et al. (2019)"),
    ("ammonia", "NH3", "7664-41-7", "Burkholder et al. (2019)"),
    ("DDT", "C14H9Cl5", "50-29-3", "Cetin et al. (2006)"),
    ("ethanol", "C2H6O", "64-17-5", "Burkholder et al. (2019)"),
    ("phenol", "C6H6O", "108-95-2", "Schwardt et al. (2021)"),
    ("ethanoic acid", "C2H4O2", "64-19-7", "Burkholder et al. (2019)"),
    ("hydrogen peroxide", "H2O2", "7722-84-1", "Burkholder et al. (2019)"),
    ("nitric acid", "HNO3", "7697-37-2", "Lelieveld and Crutzen (1991)"),
]
RT = 8.314462618 * 298.15                # joule for one mole at 25 degrees
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def number(text):
    """1.3×10−5 of the text of the PDF is 1.3e-05."""
    m = re.fullmatch("([0-9.]+)(?:\u00d710([\u2212-]?[0-9]+))?", text)
    return "" if m is None else f"{float(m[1]) * 10 ** int((m[2] or '0').replace(chr(0x2212), '-')):.3g}"


def extract(path):
    lines = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace").split("\n")
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["substance", "formula", "cas", "hcp_mol_per_m3_Pa", "temperature_K", "reference"])
    for name, formula, cas, reference in ROWS:
        at = next(i for i, line in enumerate(lines) if "[" + cas + "]" in line)
        for line in lines[at - 3:at + 9]:                   # the name stands up to three lines above the number
            m = re.search("(\\S+) +(\\S+) +" + re.escape(reference), line)
            if m and number(m[1]):
                w.writerow([name, formula, cas, number(m[1]), m[2], reference])
                break
        else:
            fault(f"no row for {name} from {reference}")
    return out.getvalue()


def read():
    with open(EXTRACT, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    """The ratio of air and water from each constant: 1/(H RT)."""
    rows = read()
    if [r["substance"] for r in rows] != [r[0] for r in ROWS]:
        fault("the rows are not the rows of the list")
    ratios = [1 / (float(r["hcp_mol_per_m3_Pa"]) * RT) for r in rows]
    for r, k in zip(rows, ratios):
        print(f"{r['substance']:22}{r['hcp_mol_per_m3_Pa']:>9}  air/water {k:.2g}")
    if max(ratios) / min(ratios) < 1e8:
        fault("the ladder is shorter than eight powers of ten")
    known = {"oxygen": 31.0, "benzene": 0.224, "nitric acid": 1.92e-7}
    for r, k in zip(rows, ratios):
        if r["substance"] in known and abs(k / known[r["substance"]] - 1) > 0.02:
            fault(f"{r['substance']}: {k:g}")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: digest for digest, name in (line.split() for line in f if line.strip())}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want.get(NAME):
            fault(NAME + " is not the file that we read")
            return
    text = extract(path)
    if write:
        with open(EXTRACT, "w", encoding="utf-8") as f:
            f.write(text)
    with open(EXTRACT, encoding="utf-8") as f:
        if f.read() != text:
            fault("the extract does not come from this paper")


def main(args):
    write = args[:1] == ["--write"]
    args = args[1:] if write else args
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
