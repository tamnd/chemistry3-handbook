"""Fetch the source of the data set proton-cycle and check the numbers.

R. Jinnouchi, F. Karsai, G. Kresse, Correction, Chem. Sci. 2025, 16, 10061, Table 1, from the full text of Europe PMC.

usage:
  python3 -I fetch.py DIR       download the text to DIR, compare its table with ours, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-24.

The checks:
  * half of the splitting, the ionization and the proton in water add up to the last column, within the last digit of each;
  * the energy of the bond and the Gibbs energy of the splitting differ by nearly the same in each row.
"""

import csv
import hashlib
import os
import re
import sys
import urllib.request

SOURCE = "PMC12093154.xml"
URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12093154/fullTextXML"
HERE = os.path.dirname(os.path.abspath(__file__))

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table():
    with open(os.path.join(HERE, "extract", "table-1.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows, worst, gaps = table(), 0, []
    for r in rows:
        total = float(r["at_G_eV"]) / 2 + float(r["ion_G_eV"]) + float(r["proton_eV"])
        off = abs(total + float(r["electrode_V"]))
        worst = max(worst, off)
        if off > 0.0151:
            fault(f"{r['way']}: the sum is {total:.3f}, and the paper has {r['electrode_V']}")
        gaps.append(float(r["at_E_eV"]) - float(r["at_G_eV"]))
    if not (min(gaps) > 0.515 and max(gaps) < 0.545):
        fault("the step from the energy to the Gibbs energy is not nearly the same: " + ", ".join(f"{x:.2f}" for x in gaps))
    print(f"{len(rows)} rows; each sum meets the last column within {worst:.3f} V")


def compare(text):
    """The numbers of the table in the source against ours, in the order of the page."""
    body = text[text.index("<tbody>"):text.index("</tbody>")]
    ours = [[r[k] for k in ("at_E_eV", "at_G_eV", "ion_G_eV", "proton_eV", "proton_error_eV", "electrode_V", "electrode_error_V")] for r in table()]
    theirs = []
    for row in re.findall(r"<tr>.*?</tr>", body, re.S):
        cells = [re.sub(r"<[^>]*>", "", x) for x in re.findall(r"<td.*?</td>", row, re.S)]
        theirs.append(re.findall(r"-?\d+\.\d+", " ".join(cells[1:]).replace("\u2212", "-")))
    if theirs != ours:
        fault("the table in the source is not our table")
    else:
        print("the table in the source and ours have the same 49 numbers")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SOURCE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if sha256(path) != want[SOURCE]:
        print("note: the source is not byte for byte the file of the first download; the table is compared now")
    with open(path, encoding="utf-8") as f:
        compare(f.read())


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
