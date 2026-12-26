"""Fetch the pages of the data set water-light-and-heavy and check the numbers.

Nine lines of three kinds of water in the gas, from the tables of T. Shimanouchi in the NIST Chemistry WebBook,
https://webbook.nist.gov/cgi/cbook.cgi?ID=C7732185&Mask=800 and the two pages of the kinds with D.

usage:
  python3 -I fetch.py DIR       download the three pages to DIR and look for the nine numbers in them
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-25.
"""

import csv
import math
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = "https://webbook.nist.gov/cgi/cbook.cgi?ID=%s&Mask=800"
KINDS = {"H2O": "C7732185", "D2O": "C7789200", "HDO": "C14940637"}
UNIT = 130.2794  # the wavenumber in 1/cm of a spring of 1 N/m with a mass of 1 u
COSINE = math.cos(math.radians(104.5))

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def forecast(k, between, angle, m1, m2, mo):
    """The three lines of a bent molecule: the solutions of the cubic equation of the springs and the masses."""
    s = math.sin(math.radians(104.5))
    g = [[1 / m1 + 1 / mo, COSINE / mo, -s / mo], [COSINE / mo, 1 / m2 + 1 / mo, -s / mo],
         [-s / mo, -s / mo, 1 / m1 + 1 / m2 + 2 * (1 - COSINE) / mo]]
    f = [[k, between, 0], [between, k, 0], [0, 0, angle]]
    a = [[sum(g[i][n] * f[n][j] for n in range(3)) for j in range(3)] for i in range(3)]
    trace = a[0][0] + a[1][1] + a[2][2]
    pairs = sum(a[i][i] * a[j][j] - a[i][j] * a[j][i] for i, j in ((0, 1), (0, 2), (1, 2)))
    det = (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
           + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
    p, q = pairs - trace**2 / 3, -2 * trace**3 / 27 + trace * pairs / 3 - det
    size = 2 * math.sqrt(-p / 3)
    turn = math.acos(max(-1, min(1, 3 * q / (p * size)))) / 3
    return sorted(UNIT * math.sqrt(trace / 3 + size * math.cos(turn - 2 * math.pi * n / 3)) for n in range(3))


def springs(in_step, bend, against, m, mo):
    """Three springs from the three lines of a molecule with two equal ends."""
    a, b, c = 1 / m + (1 + COSINE) / mo, 1 / m + (1 - COSINE) / mo, 1 / m**2 + 2 / (m * mo)
    one, two, three = ((x / UNIT) ** 2 for x in (in_step, bend, against))
    total, product = one + two, one * two / (2 * c)
    p = (total + math.sqrt(total**2 - 8 * a * b * product)) / (2 * a)
    return (p + three / b) / 2, (p - three / b) / 2, product / p


def check():
    mass = {r["atom"]: float(r["mass_u"]) for r in table("masses.csv")}
    lines = {(r["kind"], int(r["dance"])): float(r["wavenumber_cm"]) for r in table("lines.csv")}
    if len(lines) != 9:
        fault(f"{len(lines)} lines and not 9")
    ends = {"H2O": ("H1", "H1"), "D2O": ("H2", "H2"), "HDO": ("H1", "H2")}
    for source, most in (("H2O", 1.5), ("D2O", 1.5)):
        set_of = springs(*(lines[source, n] for n in (1, 2, 3)), mass[ends[source][0]], mass["O16"])
        print(f"springs from {source}: {set_of[0]:.1f}, {set_of[1]:.1f} and {set_of[2]:.2f} N/m")
        for kind, (left, right) in ends.items():
            told = forecast(*set_of, mass[left], mass[right], mass["O16"])
            found = sorted(lines[kind, n] for n in (1, 2, 3))
            off = [100 * (t / f - 1) for t, f in zip(told, found, strict=True)]
            print(f"  {kind}:", ", ".join(f"{t:.1f} for {f} ({o:+.1f} %)" for t, f, o in zip(told, found, off, strict=True)))
            if max(map(abs, off)) > (0.001 if kind == source else most):
                fault(f"{kind} from {source} is off by more than {most} percent")


def compare(out):
    os.makedirs(out, exist_ok=True)
    for n, (kind, number) in enumerate(KINDS.items()):
        path = os.path.join(out, kind + ".html")
        if not os.path.exists(path):
            time.sleep(5 if n else 0)
            request = urllib.request.Request(PAGE % number, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as reply, open(path, "wb") as f:
                f.write(reply.read())
        with open(path, encoding="utf-8", errors="replace") as f:
            text = re.sub(r"<[^>]*>", " ", f.read())
        for row in table("lines.csv"):
            if row["kind"] == kind and row["wavenumber_cm"] not in text:
                fault(f"the page of {kind} does not have {row['wavenumber_cm']}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args != ["--check"]:
        compare(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
