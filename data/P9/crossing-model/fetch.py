#!/usr/bin/env python3
"""Two models for a bond that turns: two curves over an angle, and the chance to keep a character at a crossing of two lines.

usage:
  python3 -I fetch.py DIR       nothing to download: the numbers are ours; checks them
  python3 -I fetch.py --check   the same

ground(a) and excited(a) are energies in kJ/mol at the angle a in degrees, 0 bent and 180 straight. keep(h, v) is the formula of Landau and
Zener for the coupling h in kJ/mol and the speed v in m/s. The figures of P9 Chapter 9 import this file.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NA, HBAR = 6.02214076e23, 6.62607015e-34 / (2 * math.pi)
SLOPES = 200.0                                    # kJ/mol for each angstrom, difference of the two slopes


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


HINGE = {r["name"]: float(r["value"]) for r in table("hinge.csv")}


def _hill():
    """The height of the sin^2 term for which the lower curve has its top at HINGE["top"]. The top of e/2 (1 + c) + b (1 - c^2) is at c = e / (4 b)."""
    e, top = HINGE["bent"], HINGE["top"]
    low, high = e / 4, 10 * top
    for _ in range(200):
        b = (low + high) / 2
        if e / 2 + b + e * e / (16 * b) > top:
            high = b
        else:
            low = b
    return b


HILL = _hill()


def ground(a):
    c = math.cos(math.radians(a))
    return HINGE["bent"] / 2 * (1 + c) + HILL * (1 - c * c)


def excited(a):
    c = math.cos(math.radians(a))
    return HINGE["excited_turned"] + (HINGE["excited_flat"] - HINGE["excited_turned"]) * c * c


def exponent(h, v, slopes=SLOPES):
    return 2 * math.pi * (h * 1e3 / NA) ** 2 / (HBAR * v * (slopes * 1e3 / NA * 1e10))


def keep(h, v, slopes=SLOPES):
    return math.exp(-exponent(h, v, slopes))


def by_steps(h, v, slopes=SLOPES, far=3000.0, dt=0.02):
    """The same chance from the two coupled equations of the electrons, in steps of time. Energies in units of h, time in units of hbar / h."""
    rate = v * (slopes * 1e3 / NA * 1e10) * HBAR / (h * 1e3 / NA) ** 2         # how fast the lines part, in these units
    t, a, b, n = -far, 1 + 0j, 0j, round(2 * far / dt)

    def f(t, a, b):
        d = rate * t / 2
        return -1j * (d * a + b), -1j * (a - d * b)

    for _ in range(n):
        k1 = f(t, a, b)
        k2 = f(t + dt / 2, a + dt / 2 * k1[0], b + dt / 2 * k1[1])
        k3 = f(t + dt / 2, a + dt / 2 * k2[0], b + dt / 2 * k2[1])
        k4 = f(t + dt, a + dt * k3[0], b + dt * k3[1])
        a += dt / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        b += dt / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        t += dt
    return abs(a) ** 2 / (abs(a) ** 2 + abs(b) ** 2)


def check():
    bad = 0
    for r in table("crossing.csv"):
        h, v, s = float(r["coupling_kj_mol"]), float(r["speed_m_s"]), float(r["slope_difference_kj_mol_angstrom"])
        bad |= abs(exponent(h, v, s) - float(r["exponent"])) > 0.001 or abs(keep(h, v, s) - float(r["chance_to_keep"])) > 0.001
    top = max(range(1800), key=lambda k: ground(k / 10)) / 10
    print(f"lower curve: {ground(0):.1f} at 0, {ground(top):.1f} at {top:.1f}, {ground(180):.1f} at 180 degrees")
    print(f"upper curve: {excited(0):.1f} at 0, {excited(90):.1f} at 90 degrees, gap {excited(90) - ground(90):.1f} kJ/mol")
    bad |= abs(ground(top) - HINGE["top"]) > 0.01
    two = by_steps(5.0, 1000.0, far=60.0, dt=0.005)
    print(f"coupling 5 at 1000 m/s: formula {keep(5, 1000):.3f}, step by step {two:.3f}")
    bad |= abs(two - keep(5, 1000)) > 0.02
    print("fault" if bad else "all good")
    return int(bad)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(check())
