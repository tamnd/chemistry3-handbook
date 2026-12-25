#!/usr/bin/env python3
"""The distances of the oxygen atoms in liquid water between 244 and 293 K, measured with X-rays by Benmore, Gallington and Soignard.

usage:
  python fetch.py --check          check the numbers, without the network
  python fetch.py FOLDER           get the two files of the source into FOLDER, and compare them with extract/ as well
  python fetch.py --write FOLDER   write extract/ again from the files in FOLDER
"""

import csv
import hashlib
import io
import os
import sys
import urllib.request
from math import pi, sin

HERE = os.path.dirname(os.path.abspath(__file__))
# name of the table: number of the file on figshare, its MD5 there, the head of the first column, the part that is kept, the unit
FILES = {
    "g-oo": ("14514803", "884f65a24a61232db00ed946d32166b0", "r_nm", (2.0, 12.0), 0.1),
    "s-oo": ("14514806", "cc2ddac2fe2427aa2fd3d1a77583da84", "Q_per_nm", (0.0, 20.3), 10.0),
}
URL = "https://ndownloader.figshare.com/files/"
STEP_R, STEP_Q = 0.002, 0.25                               # nm, 1/nm
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def source(folder, name):
    """The file of the source as text, fetched when it is not there."""
    number, md5, *_ = FILES[name]
    path = os.path.join(folder, number + ".dat")
    if not os.path.exists(path):
        os.makedirs(folder, exist_ok=True)
        request = urllib.request.Request(URL + number, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        data = f.read()
    if hashlib.md5(data).hexdigest() != md5:
        fault(f"{number}.dat is not the file that we read")
    return data.decode("latin-1").splitlines()


def tables(folder):
    """The files of extract/ as text. The temperatures go up, and the lengths are in nm."""
    out = {}
    for name, (_, _, head, (low, high), unit) in FILES.items():
        lines = source(folder, name)
        dens = [float(v) for v in next(x for x in lines if x.startswith("Number densities")).split("\t")[2:]]
        temp = [float(v) for v in next(x for x in lines if x.startswith("Temperatures")).split("\t")[1:] if v.strip()]
        order = sorted(range(len(temp)), key=lambda k: temp[k])
        f = io.StringIO()
        w = csv.writer(f, lineterminator="\n")
        w.writerow([head] + [f"{temp[k]:g}K" for k in order])
        for line in lines:
            try:
                p = [float(v) for v in line.split()]
            except ValueError:
                continue
            if len(p) == len(temp) + 1 and low <= p[0] <= high:
                w.writerow([f"{p[0] * unit:.3f}"] + [f"{p[k + 1]:.4f}" for k in order])
        out[name + ".csv"] = f.getvalue()
        f = io.StringIO()
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["T_K", "molecules_per_nm3"])
        w.writerows([f"{temp[k]:g}", f"{1000 * dens[k]:.2f}"] for k in order)
        if out.setdefault("density.csv", f.getvalue()) != f.getvalue():
            fault("the two files have different densities")
    return out


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.reader(f))


def check():
    (head, *g), (head_s, *s), (_, *dens) = table("g-oo"), table("s-oo"), table("density")
    if head[1:] != head_s[1:] or head[1:] != [r[0] + "K" for r in dens] or len(dens) != 14:
        fault("the three tables have different temperatures")
    g, s = [[float(v) for v in r] for r in g], [[float(v) for v in r] for r in s]
    for rows, step in ((g, STEP_R), (s, STEP_Q)):
        if any(abs(b[0] - a[0] - step) > 1e-6 for a, b in zip(rows, rows[1:])):
            fault("a row is missing")
    for k, (t, rho) in enumerate(dens, 1):
        rho = float(rho)
        near = sum(4 * pi * rho * r[0] ** 2 * r[k] * STEP_R for r in g if 0.24 <= r[0] <= 0.33)
        if not 4.2 < near < 4.5:
            fault(f"{t} K: {near:.2f} neighbours up to 0.33 nm")
        # the way from S(Q) to g(r), with a soft end of the sum. It gives a lower peak at the same place
        def back(d):
            total = 0
            for r in s:
                x = pi * r[0] / s[-1][0]
                total += r[0] * (r[k] - 1) * sin(r[0] * d) * sin(x) / x * STEP_Q
            low = sum((STEP_Q * (i + 0.5)) * (s[0][k] - 1) * sin(STEP_Q * (i + 0.5) * d) * STEP_Q for i in range(17))
            return 1 + (total + low) / (2 * pi**2 * rho * d)
        ours, theirs = max((back(0.26 + 0.002 * i), 0.26 + 0.002 * i) for i in range(26)), max((r[k], r[0]) for r in g if r[0] < 0.35)
        if abs(ours[1] - theirs[1]) > 0.0041 or not 0.75 < ours[0] / theirs[0] < 1:
            fault(f"{t} K: the peak from S(Q) is {ours[0]:.2f} at {ours[1]:.3f} nm, the peak of g(r) is {theirs[0]:.2f} at {theirs[1]:.3f} nm")
    print(f"{len(dens)} temperatures, {len(g)} distances, {len(s)} values of Q")


def main(args):
    if len(args) == 2 and args[0] == "--write":
        for name, text in tables(args[1]).items():
            with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                f.write(text)
        check()
        return 1 if faults else 0
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        for name, text in tables(args[0]).items():
            with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
                if f.read() != text:
                    fault(f"{name} is not what the source gives now")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
