"""Fetch the source of the data set bates-bower-1954 and check the numbers.

R. G. Bates and V. E. Bower, "Standard potential of the silver-silver-chloride electrode from 0 to 95 C and the
thermodynamic properties of dilute hydrochloric acid solutions", Journal of Research of the National Bureau of Standards
53, 283-290 (1954), doi:10.6028/jres.053.037.

usage:
  python3 -I fetch.py DIR       download the scan of the paper to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The numbers are typed from the page images, so the program cannot read them from the scan. The scan is there for a person
who wants to compare. Date of the first download: 2026-12-22.

The checks:
  * Tables 1, 2 and 3 belong together: E + 2 (RT ln10 / F)(log m + log gamma) is the standard voltage of Table 1, with the
    constants of the paper;
  * column "E0_eq4_V" of Table 1 follows from equation 4 of the paper, and "delta_mV" is its distance from the measured one.
Rows of the paper that do not fit are in KNOWN. The extract keeps the printed numbers.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

PDF = "jresv53n5p283_A1b.pdf"
URL = "https://nvlpubs.nist.gov/nistpubs/jres/53/" + PDF
HERE = os.path.dirname(os.path.abspath(__file__))
R, F, ZERO = 8.31439, 96493.1, 273.160             # J/(mol K), C/mol and K, as the paper has them
KNOWN = {
    (10, 0.02): "E is 0.42853 in print; 0.42863 fits Table 3 and the neighbours in the row",
}
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def check():
    first = {int(r["t_C"]): r for r in table("table-1")}
    worst, count = 0, 0
    for volt, gamma in zip(table("table-2"), table("table-3")):
        m = volt["m"]
        if m != gamma["m"]:
            fault(f"the rows of Tables 2 and 3 are not in the same order at m = {m:g}")
        for name in list(volt)[1:]:
            t = int(name[1:])
            step = math.log(10) * R * (t + ZERO) / F
            off = 1e3 * (volt[name] + 2 * step * math.log10(m * gamma[f"g{t}"]) - first[t]["E0_V"])
            fits = abs(off) < (0.03 if t <= 60 else 0.12)     # Table 3 has one digit less above 60 C, and so has Table 2
            if fits == ((t, m) in KNOWN):
                fault(f"{t} C, m = {m:g}: {off:+.3f} mV from Table 1")
            if fits and t <= 60:
                worst = max(worst, abs(off))
            count += 1
    for t, r in first.items():
        if t > 90:
            continue
        eq4 = 0.23659 - 4.8564e-4 * t - 3.4205e-6 * t**2 + 5.869e-9 * t**3
        if abs(eq4 - r["E0_eq4_V"]) > 1.5e-5:
            fault(f"{t} C: equation 4 gives {eq4:.5f}")
        if abs(1e3 * (r["E0_eq4_V"] - r["E0_V"]) - r["delta_mV"]) > 0.006:
            fault(f"{t} C: delta does not follow from its row")
    print(f"{count} voltages; up to 60 C the three tables agree within {worst:.3f} mV")
    print(f"{len(KNOWN)} number of the paper is known not to fit; see KNOWN")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if sha256(path) != want[PDF]:
        fault("the scan is not the file that was read for this data set; compare the tables by eye")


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
