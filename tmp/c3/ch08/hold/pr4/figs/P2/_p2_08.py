"""Shared by the figures of P2, Chapter 8: the colours of the cabbage juice, the constants, and the numbers of the text.

Each number that the text of the chapter gives for a solution is computed here and checked with an `assert`.
"""

import math
import random

from chb.figlib import elements as el
from chb.figlib import tint

# The colours of red cabbage juice from acid to base, in words after wu2022. The shades on the page are our choice.
CABBAGE = {"red": "#C4203A", "pink": "#DC7397", "purple": "#7D4B99", "blue": "#3C62A8", "green": "#4F9560",
           "yellow": "#D9BF3C"}
PROTON = "accent"        # the proton that moves has this colour in each figure
ACID = "#B3472F"         # a curve or a bar of an acid
BASE = "#2F5D9B"         # a curve or a bar of a base

KW = 1.0e-14             # at 25 °C (iapws2024, Table 3: pKw = 13.99)
KA = 10 ** -4.76         # ethanoic acid at 25 °C (iupac2026, the dataset of IUPAC)


def juice(c, x, y, w, h, colour, full=0.72):
    """A cup with its lower left corner at (x, y), wider at the top, with juice up to the part `full` of its height."""
    lean = 0.14 * w

    def side(t):
        return lean * t
    c.path([(x - side(0), y), (x + w, y), (x + w + side(full), y + full * h), (x - side(full), y + full * h)],
           color=None, closed=True, fill=colour)
    c.path([(x - side(1.0), y + h), (x, y), (x + w, y), (x + w + side(1.0), y + h)], width=0.9)


# ------------------------------------------------------------------------------- flat molecules of balls and sticks
HEAVY, LIGHT = 0.42, 0.29                              # the radius of a ball, in angstroms of the drawing


def _along(p, angle, d):
    return p[0] + d * math.cos(math.radians(angle)), p[1] + d * math.sin(math.radians(angle))


def acid_atoms():
    """The atoms of ethanoic acid without the proton of its acid group, flat, in angstroms, and their bonds. The O
    atom that held the proton is the last one."""
    c2, c1 = (0.0, 0.0), _along((0, 0), 210, 1.5)
    o1, o2 = _along(c2, 90, 1.21), _along(c2, -30, 1.35)
    hs = [_along(c1, a, 1.09) for a in (120, 210, 300)]
    return [("C", *c2), ("C", *c1), ("O", *o1), *(("H", *h) for h in hs), ("O", *o2)], \
        [(0, 1, 1), (0, 2, 2), (1, 3, 1), (1, 4, 1), (1, 5, 1), (0, 6, 1)]


def sticks(c, atoms, bonds, at=(0.0, 0.0), scale=1.0, moving=()):
    """Balls and sticks at `at`. `moving` are the numbers of the balls that have the colour of the proton that moves."""
    pts = [(at[0] + scale * x, at[1] + scale * y) for _, x, y in atoms]
    for i, j, order in bonds:
        (x0, y0), (x1, y1) = pts[i], pts[j]
        n = math.hypot(x1 - x0, y1 - y0)
        ux, uy = -(y1 - y0) / n * 0.09 * scale, (x1 - x0) / n * 0.09 * scale
        for k in ((0,) if order == 1 else (-1, 1)):
            c.segment((x0 + k * ux, y0 + k * uy), (x1 + k * ux, y1 + k * uy), width=1.0)
    for k, ((s, *_), p) in enumerate(zip(atoms, pts, strict=True)):
        r = scale * (LIGHT if s == "H" else HEAVY)
        if k in moving:
            c.circle(p, r, n=36, fill=tint(PROTON, 0.25), color="ink", width=0.7)
        else:
            el.atom(c, p, s, r=r, show="none" if s == "H" else "symbol")
    return pts


# ------------------------------------------------------------------------------- the pH of a solution
def root(f, lo, hi):
    """The place where the growing function f is zero, by halving."""
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return (lo + hi) / 2


def weak_h(conc, ka=KA, kw=KW):
    """The H3O+ of a weak acid (mol/L), from the balance of the charges: h = Kw/h + conc Ka/(h + Ka)."""
    return 10 ** root(lambda x: 10 ** x - kw / 10 ** x - conc * ka / (10 ** x + ka), -14, 2)


def ph(h):
    return -math.log10(h)


def part_split(conc, ka=KA):
    """The part of the acid that has given its proton."""
    return ka / (weak_h(conc, ka) + ka)


assert round(ph(weak_h(0.10)), 2) == 2.88 and round(100 * part_split(0.10), 1) == 1.3
assert round(ph(weak_h(0.83)), 2) == 2.42 and round(100 * part_split(0.83), 2) == 0.46
assert round(ph(weak_h(0.0010)), 2) == 3.91 and round(100 * part_split(0.0010)) == 12


# ------------------------------------------------------------------------------- the pH and the colours
PKW = {0: 14.95, 25: 13.99, 50: 13.26, 75: 12.70, 100: 12.25}      # iapws2024, Table 3, at 0.1 MPa
JUICE = ((2, 3, "red"), (3, 5, "pink"), (5, 7.5, "purple"), (7.5, 8.5, "blue"), (8.5, 10.5, "green"),
         (10.5, 12, "yellow"))                         # wu2022 gives whole pH values; the borders between them are ours


# ------------------------------------------------------------------------------- particles in a box
def places(n, box, gap, seed=1):
    """n places in the box (x0, y0, x1, y1), with at least `gap` between two of them."""
    rnd, (x0, y0, x1, y1) = random.Random(seed), box
    while True:
        out = []
        for _ in range(4000):
            p = (rnd.uniform(x0, x1), rnd.uniform(y0, y1))
            if all(math.dist(p, q) >= gap for q in out):
                out.append(p)
                if len(out) == n:
                    return out
        gap *= 0.97


PKA = {                                                # at 25 °C; from iupac2026, or computed from wagman1968
    "HSO4-": 1.99, "H3PO4": 2.15, "HF": 3.16, "CO2": 6.37, "H2PO4-": 7.21, "NH4+": 9.25, "HCO3-": 10.33,
    "HPO4^2-": 12.34, "CCl3COOH": 0.51, "CH2ClCOOH": 2.87, "HCOOH": 3.74, "C6H5COOH": 4.20, "CH3COOH": 4.76,
    "C6H5OH": 9.98, "CH3NH3+": 10.58}
