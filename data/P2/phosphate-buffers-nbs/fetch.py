"""Fetch the two sources of the data set phosphate-buffers-nbs and check the numbers.

R. G. Bates and S. F. Acree, "pH values of certain phosphate-chloride mixtures, and the second dissociation constant of
phosphoric acid from 0 to 60 C", Journal of Research of the National Bureau of Standards 30, 129-155 (1943),
doi:10.6028/jres.030.012.
V. E. Bower, M. Paabo and R. G. Bates, "A standard for the measurement of the pH of blood and other physiological media",
Journal of Research of the National Bureau of Standards 65A, 267-270 (1961), doi:10.6028/jres.065A.031.

usage:
  python3 -I fetch.py DIR       download the scans of the papers to DIR and check them, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The tables are typed from the images of the pages. The scans are there for a person who wants to compare. Date of the
first download: 2026-12-22.

The checks:
  * K2 of Table 5 is 10 to the power of -pK2, and pK2 lies within 0.004 of the line of the authors (equation 19);
  * every pH of Tables 8 and 10 lies within 0.006 of equation 24 with the constants of Table 4, but for one that is a
    misprint: solution A6 at 40 C;
  * the pH of the blood standard is equation 6 of the paper of 1961.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

PDFS = {"jresv30n2p129_A1b.pdf": "https://nvlpubs.nist.gov/nistpubs/jres/30/jresv30n2p129_A1b.pdf",
        "jresv65An3p267_A1b.pdf": "https://nvlpubs.nist.gov/nistpubs/jres/65A/jresv65An3p267_A1b.pdf"}
HERE = os.path.dirname(os.path.abspath(__file__))
TABLE_4 = {25: (1.5294, 1.2532), 40: (1.5750, 1.2654)}   # 3A and B a_i of Bates and Acree
MISPRINT = ("A6", 40)
faults = []


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    pk = {}
    for i, r in enumerate(table("table-5")):
        t, p = float(r["t_C"]), float(r["pK2"])
        T = t + 273.16                                   # the kelvin of 1943
        pk[int(t)] = p
        near(f"the temperature {t:g}", t, 5 * i, 0)
        near(f"K2 at {t:g} C", float(r["K2_e8"]), 10 ** (8 - p), 0.012)
        near(f"pK2 at {t:g} C", p, 1979.5 / T - 5.3541 + 0.019840 * T, 0.004)
    near("the rows of Table 5", len(pk), 13, 0)
    count = 0
    for name in ("table-8", "table-10"):
        for r in table(name):
            m1, m2 = float(r["m1"]), float(r["m2"])
            root = math.sqrt(2 * m1 + 3 * m2)            # NaCl is as strong as NaH2PO4
            for t, (a3, ba) in TABLE_4.items():
                if not r[f"pH_{t}"]:
                    continue
                want = pk[t] + math.log10(m2 / m1) - a3 * root / (1 + ba * root)
                got = float(r[f"pH_{t}"])
                if (r["solution"], t) == MISPRINT:
                    near("the misprint", got - want, -0.09, 0.003)
                    got += 0.090
                near(f"{r['solution']} at {t} C", got, want, 0.006)
                count += 1
    near("the pH values of Tables 8 and 10", count, 48, 0)
    blood = table("blood-table-3")
    for r in blood:
        T = float(r["t_C"]) + 273.15
        near(f"blood standard at {r['t_C']} C", float(r["pH"]), 1592.07 / T - 2.3392 + 0.014798 * T, 0.0015)
    near("the rows of the blood standard", len(blood), 12, 0)
    print(f"{len(pk)} values of pK2, {count} pH values of 1943 with one misprint, {len(blood)} of 1961")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for pdf, url in PDFS.items():
        path = os.path.join(out, pdf)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[pdf]:
                faults.append("sum")
                print(f"fault: {pdf} is not the file that was read for this data set; compare the tables by eye")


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
