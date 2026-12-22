"""Fetch the source of the data set craig-1960 and check the numbers.

D. N. Craig, J. I. Hoffman, C. A. Law and W. J. Hamer, "Determination of the value of the faraday with a silver-perchloric
acid coulometer", Journal of Research of the National Bureau of Standards 64A, 381-402 (1960), doi:10.6028/jres.064a.040.

usage:
  python3 -I fetch.py DIR       download the scan of the paper to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The numbers are typed from the page image, so the program cannot read them from the scan. The scan is there for a person
who wants to compare. Date of the first download: 2026-12-22.

The checks:
  * the voltage over the resistance gives the current, and the current times the time gives the charge;
  * the mass over the charge gives the uncorrected equivalent, and the correction for impurities is small;
  * the means of the paper: all runs, the silver of the mint, the purified silver, and the runs of the final value;
  * the second typing is the same as the first.
Rows of the paper that do not fit are in KNOWN. The extract keeps the printed numbers.
"""

import csv
import hashlib
import os
import sys
import urllib.request

URL = "https://nvlpubs.nist.gov/nistpubs/jres/64A/jresv64An5p381_A1b.pdf"
PDF = "jresv64An5p381_A1b.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
KNOWN = {18: 0.033, 27: 0.050}          # C between the printed charge and current times time
MEANS = {                               # mg/C; pages 395 and 396
    (1, 31): 1.117965,
    (1, 17): 1.117962,                  # silver of the mint
    (18, 31): 1.117968,                 # purified silver
    (18, 26): 1.117972,                 # purified and melted in vacuum: the final value
}
SILVER = 107.8682                       # g/mol, the standard atomic weight of today

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        fault(f"{what}: {got:.8g}, want {want:.8g} within {tol:g}")


def rows(folder):
    with open(os.path.join(HERE, folder, "runs.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    table = rows("extract")
    if table != rows("typed-again"):
        fault("the two typings are not the same")
    if [int(r["run"]) for r in table] != list(range(1, 32)):
        fault("the runs are not 1 to 31")
    final = []
    for r in table:
        n = int(r["run"])
        time, volt, ohm, amp, charge, mass, raw, eq = (float(r[k]) for k in (
            "time_s", "cell_V", "resistance_ohm", "current_A", "charge_C", "silver_dissolved_g",
            "equivalent_uncorrected_mg_per_C", "equivalent_mg_per_C"))
        near(f"run {n}, current", volt / ohm, amp, 7e-8)
        near(f"run {n}, charge", abs(amp * time - charge), KNOWN.get(n, 0), 0.006)
        near(f"run {n}, uncorrected equivalent", 1000 * mass / charge, raw, 1.1e-6)
        near(f"run {n}, correction", eq, raw, 3e-5)
        final.append(eq)
    for (a, b), want in MEANS.items():
        near(f"the mean of runs {a} to {b}", sum(final[a - 1:b]) / (b - a + 1), want, 6e-7)
    print(f"{len(table)} runs; with {SILVER} g/mol the final value gives {1000 * SILVER / MEANS[18, 26]:.1f} C/mol")
    print(f"{len(KNOWN)} rows of the paper are known not to fit; see KNOWN")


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
        fault("the scan is not the file that was read for this data set; compare the table by eye")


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
