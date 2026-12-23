"""Calculate the data set hydrogen-momentum and check its numbers.

The numbers are the chances that quantum mechanics gives for the size of the momentum of the electron in the lowest state of hydrogen.
They are calculated and not measured, so there is no source to fetch. The formula is 32 p^2 / (pi (1 + p^2)^4), with p in units of hbar/a0.

usage:
  python3 -I fetch.py DIR       calculate the table again and write it to DIR
  python3 -I fetch.py --check   check the numbers of the folder extract

The checks: each chance is the area under the formula, all chances together are 100 percent, the average of p^2 is one, and the closed form
of the area gives the same.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EDGES = [0, 0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4, 1.6, 1.8, 2, 2.4, 3]
FAR = 400.0                                       # units of hbar/a0; what lies beyond is less than one part in 10^13


def chance(p):
    return 32 * p * p / (math.pi * (1 + p * p) ** 4)


def area(f, a, b, n=4000):
    """Simpson's rule."""
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def closed(p):
    """The chance of a momentum smaller than p, by the substitution p = tan(t)."""
    t = math.atan(p)
    return 32 / math.pi * (t / 16 - math.sin(4 * t) / 64 + math.sin(2 * t) ** 3 / 48)


def rows():
    out = [(f"{a:g}", f"{b:g}", 100 * area(chance, a, b)) for a, b in zip(EDGES, EDGES[1:])]
    return [*out, ("3", "", 100 * (area(chance, 3, 20) + area(chance, 20, FAR, 40000)))]


def write(folder):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "hydrogen-momentum.csv"), "w", encoding="utf-8") as f:
        f.write("from_hbar_per_a0,to_hbar_per_a0,chance_percent\n")
        for a, b, c in rows():
            f.write(f"{a},{b},{c:.2f}\n")


def check(folder):
    faults = []
    with open(os.path.join(folder, "hydrogen-momentum.csv"), encoding="utf-8") as f:
        table = list(csv.DictReader(f))
    for row, (a, b, c) in zip(table, rows(), strict=True):
        if (row["from_hbar_per_a0"], row["to_hbar_per_a0"]) != (a, b) or abs(float(row["chance_percent"]) - c) > 0.0051:
            faults.append(f"the line from {a}: {row['chance_percent']}, want {c:.4f}")
        again = 100 * ((closed(float(b)) if b else 1) - closed(float(a)))
        if abs(again - c) > 1e-5:
            faults.append(f"the closed form from {a}: {again:.6f}, and the area is {c:.6f}")
    total = sum(float(r["chance_percent"]) for r in table)
    square = area(lambda p: p * p * chance(p), 0, 20) + area(lambda p: p * p * chance(p), 20, FAR, 40000)
    if abs(total - 100) > 0.05 or abs(square - 1) > 1e-5:
        faults.append(f"the sum is {total:.2f} percent and the average of the square {square:.6f}")
    print(f"{len(table)} intervals; the sum is {total:.2f} percent, and the average of p^2 is {square:.4f}")
    for f in faults:
        print("fault:", f)
    return 1 if faults else 0


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        write(args[0])
        return check(args[0])
    return check(os.path.join(HERE, "extract"))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
