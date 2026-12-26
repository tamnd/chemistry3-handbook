#!/usr/bin/env python3
"""Places and distances of argon atoms and of beads that a program has moved about. Nothing here is measured.

usage:
  python fetch.py --check          check the numbers, with a second count in Python
  python fetch.py --write FOLDER   write extract/ again from the outputs of raw/count.c in FOLDER

The outputs, made with `cc -O2 -o count raw/count.c -lm`:
  ./count atoms 50 25.0 1150 5000 20000                          > crystal.txt
  ./count atoms T RHO SEED 5000 40000                            > liquid-T.txt     (T, RHO and SEED in STATES, 100 to 140 K)
  ./count atoms 85 21.25 1185 5000 40000 5000                    > liquid-85.txt    (molten at 300 K first)
  ./count atoms 150 0.2 1160 20000 200000                        > gas.txt
  ./count beads 200 120 1 1101 2000 5000 1000 5                  > trays.txt
  ./count beads 60 120 0 1104 5000 40000 5 1                     > beads-12.txt
  ./count beads 200 120 0 1102 5000 40000 5 1                    > beads-39.txt
  ./count beads 300 113 0 1103 20000 60000 5 1                   > beads-66.txt
"""

import csv
import io
import os
import sys
from math import dist, exp, pi

HERE = os.path.dirname(os.path.abspath(__file__))
SIGMA, DEPTH = 0.3486, 118.0                               # nm and K, the smooth pair curve of P6, Chapter 10
STATES = {"crystal": (50, 25.0, 1150), "liquid-85": (85, 21.25, 1185), "liquid-100": (100, 19.804, 1200), "liquid-110": (110, 18.735, 1210),
          "liquid-120": (120, 17.529, 1220), "liquid-130": (130, 16.102, 1230), "liquid-140": (140, 14.226, 1240), "gas": (150, 0.2, 1160)}
TRAYS = {"beads-12": (60, 120), "beads-39": (200, 120), "beads-66": (300, 113)}
SHOWN = ("crystal", "liquid-100", "gas")                   # the states whose places are kept
SHELLS = 135                                               # of 0.01 nm
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def energy(r):
    s = (SIGMA / r) ** 6
    return 4 * DEPTH * (s * s - s)


# ---------------------------------------------------------------------------------------------- from the outputs to extract/
def output(folder, name):
    with open(os.path.join(folder, name + ".txt"), encoding="utf-8") as f:
        rows = [x.split() for x in f if x[:2] in ("u ", "g ", "p ")]
    return ([float(r[1]) for r in rows if r[0] == "u"], [(r[1], r[2]) for r in rows if r[0] == "g"], [r[1:] for r in rows if r[0] == "p"])


def write(name, head, lines):
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(head)
    w.writerows(lines)
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as g:
        g.write(f.getvalue())


def make(folder):
    seen = {s: output(folder, s) for s in STATES}
    write("argon.csv", ("state", "T_K", "atoms_per_nm3", "seed", "energy_of_the_pairs_K"),
          [(s, *STATES[s], f"{seen[s][0][0]:.1f}") for s in STATES])
    write("argon-g.csv", ("r_nm", *STATES), [(seen["gas"][1][i][0], *(seen[s][1][i][1] for s in STATES)) for i in range(SHELLS)])
    write("argon-places.csv", ("state", "x_nm", "y_nm", "z_nm"), [(s, *p) for s in SHOWN for p in seen[s][2]])
    trays = {t: output(folder, t) for t in TRAYS}
    write("beads-g.csv", ("r_mm", *TRAYS), [(trays["beads-12"][1][i][0], *(trays[t][1][i][1] for t in TRAYS)) for i in range(len(trays["beads-12"][1]))])
    write("beads-places.csv", ("tray", "x_mm", "y_mm"),
          [(f"walls-{p[0]}", *p[1:]) for p in output(folder, "trays")[2]] + [(t, *p[1:]) for t in TRAYS for p in trays[t][2]])


# ---------------------------------------------------------------------------------------------- the check
def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def far(p, q, side):
    """The distance in a box or a tray whose sides lead back into each other. With side None it has walls."""
    if side is None:
        return dist(p, q)
    return dist([a - b - side * round((a - b) / side) for a, b in zip(p, q)], [0] * len(p))


def check():
    curve, places = table("argon-g.csv"), {}
    for r in table("argon-places.csv"):
        places.setdefault(r["state"], []).append((float(r["x_nm"]), float(r["y_nm"]), float(r["z_nm"])))
    for r in table("argon.csv"):
        name, t, rho, u = r["state"], float(r["T_K"]), float(r["atoms_per_nm3"]), float(r["energy_of_the_pairs_K"])
        if (t, rho, int(r["seed"])) != STATES[name]:
            fault(f"{name}: another state than in the head of the program")
        g = [(float(x["r_nm"]), float(x[name])) for x in curve]
        end = SHELLS * 0.01
        # the energy again, from the distances: half of the sum over the shells, and one more term for all that is farther away
        ours = sum(2 * pi * x * x * rho * v * energy(x) * 0.01 for x, v in g if v) - 8 * pi * rho * DEPTH * SIGMA**6 / (3 * end**3)
        if abs(ours - u) > 0.012 * abs(u) + 0.2:
            fault(f"{name}: {ours:.1f} K from the distances, {u:.1f} K from the pairs")
        line = f"{name}: energy {u:.1f} K from the pairs, {ours:.1f} K from g(r)"
        if name in places:
            side, p = (500 / rho) ** (1 / 3), places[name]
            d = [far(p[i], p[j], side) for i in range(500) for j in range(i)]
            last = (sum(energy(x) for x in d if x < end) / 500 - 8 * pi * rho * DEPTH * SIGMA**6 / (3 * end**3))
            line += f", {last:.1f} K from the places at the end; nearest pair {min(d):.3f} nm"
            if len(p) != 500 or min(d) < 0.29 or name != "gas" and abs(last - u) > 0.06 * abs(u):
                fault(f"{name}: the places do not belong to this state")
        if name == "gas":
            miss = max(abs(v - exp(-energy(x) / t)) for x, v in g if x > 0.38)
            line += f"; g(r) and the factor of the pair differ by at most {miss:.2f} from 0.38 nm on"
            if miss > 0.12:
                fault("the gas is not thin")
        print(line)
    trays = {}
    for r in table("beads-places.csv"):
        trays.setdefault(r["tray"], []).append((float(r["x_mm"]), float(r["y_mm"])))
    if sorted(trays) != sorted([f"walls-{i}" for i in range(1, 6)] + list(TRAYS)):
        fault("a tray is missing")
    for name, p in trays.items():
        side = None if name.startswith("walls") else TRAYS[name][1]
        low = min(far(p[i], p[j], side) for i in range(len(p)) for j in range(i))
        if len(p) != (200 if side is None else TRAYS[name][0]) or low < 5.98 or side is None and not all(2.99 <= v <= 117.01 for q in p for v in q):
            fault(f"{name}: two beads overlap, or one is outside")
    rows = table("beads-g.csv")
    for name, (n, side) in TRAYS.items():                  # the count up to 18 mm: once from g(r), once from the one tray that we keep
        rho, p = n / side**2, trays[name]
        a = sum(2 * pi * float(r["r_mm"]) * 0.25 * rho * float(r[name]) for r in rows if float(r["r_mm"]) < 18)
        b = sum(far(p[i], p[j], side) < 18 for i in range(n) for j in range(i)) * 2 / n
        print(f"{name}: {a:.2f} beads nearer than 18 mm from g(r), {b:.2f} in the one tray")
        if abs(a - b) > 0.15 * a:
            fault(f"{name}: the tray and the curve do not belong together")


def main(args):
    if len(args) == 2 and args[0] == "--write":
        make(args[1])
    elif args != ["--check"]:
        print(__doc__)
        return 2
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
