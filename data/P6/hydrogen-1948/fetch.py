"""Fetch the source of the data set hydrogen-1948 and check the numbers.

H. W. Woolley, R. B. Scott and F. G. Brickwedde, "Compilation of Thermal Properties of Hydrogen in Its Various Isotopic
and Ortho-Para Modifications", Journal of Research of the National Bureau of Standards 41, 379-475 (1948),
doi:10.6028/jres.041.037.

usage:
  python3 -I fetch.py DIR       download the scan of the paper (92 MB) to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

Tables 4 and 12 are typed from the images of pages 387 and 395. The points of Figures 3 and 5 are read from pages 389 and
395. The scan is there for a person who wants to compare. Date of the first download: 2026-12-24.

The checks:
  * the two typings of each table are the same;
  * the heat of normal hydrogen is one quarter para and three quarters ortho within 0.005 cal/(mol K);
  * a sum over the levels J(J+1) 85.35 K gives the shares of H2 within 0.15 percent points and the heats within
    0.03 cal/(mol K), and 43.03 K gives the shares of D2 within 0.12. The authors also let the molecule stretch;
  * the 27 points lie within 0.28 cal/(mol K) of the computed curve of the mixture 1 to 3 that does not change;
  * the constant of H2 + D2 = 2 HD, summed over the levels of stiff molecules, passes the 17 points of Figure 5 within 15 %
    and the 9 places on the curve within 2.5 %.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

PDF = "jresv41n5p379_A1b.pdf"
URL = "https://nvlpubs.nist.gov/nistpubs/jres/041/" + PDF
HERE = os.path.dirname(os.path.abspath(__file__))
GAS = 1.98714                                      # cal/(mol K), the value of the paper
H2, HD, D2 = 85.35, 64.26, 43.03                   # K, the temperature of the turning, from the WebBook of NIST
MASSES, FLOOR = 1.1928, 78.78                      # the factor of the masses, and the difference of the lowest levels in K
faults = []


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def read(folder, name):
    with open(os.path.join(HERE, folder, name), encoding="utf-8") as f:
        return [{k: float(v) if v else None for k, v in r.items()} for r in csv.DictReader(f)]


def ladder(first, theta, T):
    """The sum over every second level from J = first, and the heat capacity in cal/(mol K)."""
    rows = [(j * (j + 1) * theta, 2 * j + 1) for j in range(first, 40, 2)]
    w = [g * math.exp(-e / T) for e, g in rows]
    q = sum(w)
    mean = sum(a * e for a, (e, _) in zip(w, rows)) / q
    square = sum(a * e * e for a, (e, _) in zip(w, rows)) / q
    return q, GAS * (2.5 + (square - mean * mean) / T**2)


def constant(T):
    """K of H2 + D2 = 2 HD from the masses, the turning and the lowest levels. No molecule shakes."""
    hd = ladder(0, HD, T)[0] + ladder(1, HD, T)[0]
    h2 = (ladder(0, H2, T)[0] + 3 * ladder(1, H2, T)[0]) / 4
    d2 = (6 * ladder(0, D2, T)[0] + 3 * ladder(1, D2, T)[0]) / 9
    return MASSES * hd * hd / (h2 * d2) * math.exp(-FLOOR / T)


def check():
    for name in ("table-4-heats.csv", "table-12-shares.csv"):
        if read("extract", name) != read("typed-again", name):
            faults.append(name)
            print("fault: the two typings are not the same:", name)
    for r in read("extract", "table-4-heats.csv"):
        T, at = r["T_K"], f"at {r['T_K']:g} K"
        near("one to three " + at, (r["cp_para"] + 3 * r["cp_ortho"]) / 4, r["cp_normal"], 0.005)
        near("the heat of para " + at, ladder(0, H2, T)[1], r["cp_para"], 0.03)
        near("the heat of ortho " + at, ladder(1, H2, T)[1], r["cp_ortho"], 0.03)
    for r in read("extract", "table-12-shares.csv"):
        T, at = r["T_K"], f"at {r['T_K']:g} K"
        if r["para_H2_percent"] is not None:
            even, odd = ladder(0, H2, T)[0], 3 * ladder(1, H2, T)[0]
            near("the share of para H2 " + at, 100 * even / (even + odd), r["para_H2_percent"], 0.15)
        if r["para_D2_percent"] is not None:
            even, odd = 6 * ladder(0, D2, T)[0], 3 * ladder(1, D2, T)[0]
            near("the share of para D2 " + at, 100 * odd / (even + odd), r["para_D2_percent"], 0.12)
    points = read("extract", "figure-3-cold-points.csv")
    near("the number of points", len(points), 27, 0)
    gaps = [abs(r["cp"] - (ladder(0, H2, r["T_K"])[1] + 3 * ladder(1, H2, r["T_K"])[1]) / 4) for r in points]
    near("the largest gap of a point", max(gaps), 0.0, 0.28)
    print(f"27 points: {sum(gaps) / len(gaps):.3f} cal/(mol K) from the curve in the mean, {max(gaps):.3f} at most")
    points = read("extract", "figure-5-points.csv")
    near("the number of points of Figure 5", len(points), 17, 0)
    off = [100 * abs(r["K"] / constant(r["T_K"]) - 1) for r in points]
    near("the largest misfit of a constant in percent", max(off), 0.0, 15)
    for r in read("extract", "figure-5-curve.csv"):
        near(f"the curve at {r['T_K']:g} K in percent", 100 * (r["K"] / constant(r["T_K"]) - 1), 0.0, 2.5)
    print(f"17 constants: {sum(off) / len(off):.1f} percent from the sums in the mean, {max(off):.1f} at most")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=600) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[PDF]:
            faults.append("sum")
            print("fault: the scan is not the file that was read for this data set; compare the tables by eye")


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
