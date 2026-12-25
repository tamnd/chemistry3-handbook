#!/usr/bin/env python3
"""Fetch the sources of the data set heats-of-solids and check the numbers.

usage:
  python3 -I fetch.py DIR       download the thirteen files to DIR, compare checksums and rows, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

Sources: eleven text files of the NIST-JANAF tables; NSRDS-NBS 18 (copper and silver from 1 K); Ledbetter and Naimon 1974
(two elastic numbers of copper). Date of the download: 2026-12-24.

The checks:
  * the two typings of the two typed tables are the same;
  * the heat capacity, added up between two rows, gives the step of the enthalpy (cold metals) or the entropy (solids);
  * a line through C/T against T squared gives the two numbers of copper that the source prints: 0.695 mJ and 344.5 K;
  * the Debye temperature of copper from the two elastic numbers.
"""

import csv
import hashlib
import math
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
JANAF = "https://janaf.nist.gov/tables/{}.txt"
OTHERS = {
    "nbsnsrds18.pdf": "https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds18.pdf",
    "1.3253150.pdf": "https://srd.nist.gov/jpcrdreprint/1.3253150.pdf",
}
R, H, K, NA = 8.31446262, 6.62607015e-34, 1.380649e-23, 6.02214076e23
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def near(what, got, want, tol, quiet=True):
    if not abs(got - want) <= tol:
        fault(f"{what}: {got:.6g}, want {want:.6g} within {tol:g}")
    elif not quiet:
        print(f"{what}: {got:.6g}")


def read(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sums():
    """The names with "/" are files of this folder; the others are the sources."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def metal(name):
    rows = [r for r in read("extract", "cold-metals") if r["metal"] == name]
    return [(float(r["T_K"]), float(r["Cp_J_per_K_mol"]), float(r["H_minus_H0_J_per_mol"])) for r in rows]


def line(name, top):
    """C/T = gamma + a T^2 below top: gamma in mJ/(K2 mol) and the temperature of Debye in K."""
    p = [(t * t, c / t) for t, c, _ in metal(name) if t <= top]
    mx, my = (sum(v[i] for v in p) / len(p) for i in (0, 1))
    a = sum((x - mx) * (y - my) for x, y in p) / sum((x - mx) ** 2 for x, _ in p)
    return 1000 * (my - a * mx), (12 * math.pi ** 4 / 5 * R / a) ** (1 / 3)


def check():
    for name in ("cold-metals", "sound-in-copper"):
        if read("extract", name) != read("typed-again", name):
            fault(f"the two typings of {name} are not the same")
    for name in ("Cu", "Ag"):
        rows = metal(name)
        for (a, ca, ha), (b, cb, hb) in zip(rows, rows[1:]):
            if a >= 1 and b / a <= 1.34:
                near(f"{name} from {a:g} to {b:g} K", (ca + cb) / 2 * (b - a), hb - ha, 0.055 * (hb - ha))
    gamma, theta = line("Cu", 5)
    near("copper, electrons, mJ/(K2 mol)", gamma, 0.695, 0.005, False)
    near("copper, temperature of Debye, K", theta, 344.5, 1.5, False)
    gamma, theta = line("Ag", 5)
    near("silver, electrons, mJ/(K2 mol)", gamma, 0.649, 0.01, False)
    near("silver, temperature of Debye, K", theta, 226, 1.5, False)
    solids = {}
    for r in read("extract", "solids"):
        solids.setdefault(r["solid"], []).append([float(r[k]) for k in ("T_K", "Cp_J_per_K_mol", "S_J_per_K_mol")])
    if len(solids) != 11 or any(len(d) != 3 for d in solids.values()):
        fault("the number of rows")
    for name, d in solids.items():
        (a, ca, sa), (b, cb, sb) = d[1:]
        near(f"{name} from 200 to 298 K", (ca + cb) / 2 * math.log(b / a), sb - sa, 0.02 * (sb - sa))
    n = {r["name"]: float(r["value"]) * 1e11 for r in read("extract", "sound-in-copper")}
    rho, bulk, shear = 8932.0, n["bulk_modulus_copper"], n["shear_modulus_copper"]
    fast, slow = math.sqrt((bulk + 4 * shear / 3) / rho), math.sqrt(shear / rho)
    mean = (3 / (fast ** -3 + 2 * slow ** -3)) ** (1 / 3)
    edge = mean * (3 * rho / 0.063546 * NA / (4 * math.pi)) ** (1 / 3)
    near("copper from its sound, temperature of Debye, K", H * edge / K, 331.5, 0.5, False)


def get(url, path):
    if not os.path.exists(path):
        request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=600) as r, open(path, "wb") as f:
            f.write(r.read())
        time.sleep(5)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    want, rows = sums(), read("extract", "solids")
    urls = {name + ".txt": JANAF.format(name) for name in sorted({r["table"] for r in rows})} | OTHERS
    for name, url in urls.items():
        path = os.path.join(out, name)
        get(url, path)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file that was read for this data set")
    for r in rows:
        with open(os.path.join(out, r["table"] + ".txt"), encoding="utf-8") as f:
            source = {s.split("\t")[0]: s.split("\t") for s in f}
        got = source[r["T_K"]][1:3]
        if [float(v) for v in got] != [float(r["Cp_J_per_K_mol"]), float(r["S_J_per_K_mol"])]:
            fault(f"{r['table']} at {r['T_K']} K")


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
