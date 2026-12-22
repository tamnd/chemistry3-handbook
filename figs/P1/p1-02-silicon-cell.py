"""P1, Chapter 2, fig:mol-silicon-cell. The cell of the silicon crystal, and how its eight atoms are counted."""

import itertools
import math
from fractions import Fraction

import numpy as np
from _p1_02 import EURO1, EURO2, MARK, tint

from chb.figlib import FULL, figure
from chb.figlib.crystal import counted, diamond, share, sites

COLOURS = "real"   # dark mode of the site keeps them
SILICON = diamond("Si")
PLACES = [p for _, p in sites(SILICON)]
KINDS = {Fraction(1, 8): ("at the corners", EURO2), Fraction(1, 2): ("on the faces", EURO1),
         Fraction(1): ("inside", MARK)}
TALLY = {s: sum(share(p) == s for p in PLACES) for s in KINDS}
assert TALLY == {Fraction(1, 8): 8, Fraction(1, 2): 6, Fraction(1): 4}
assert sum(s * n for s, n in TALLY.items()) == 8 == counted(SILICON)["Si"]
TURN, TILT = math.radians(20), math.radians(14)


def seen(p):
    """A point of the cell on the page: (right, up, toward the reader)."""
    x, y, z = (4.6 * (t - 0.5) for t in p)
    u, w = x * math.cos(TURN) + z * math.sin(TURN), z * math.cos(TURN) - x * math.sin(TURN)
    return u, y * math.cos(TILT) - w * math.sin(TILT), y * math.sin(TILT) + w * math.cos(TILT)


@figure("p1-02-silicon-cell", size=(FULL, 2.9), panels=2, kind="crystal",
        alt="Left: a cube with 18 atoms of silicon. Eight are at its corners, six in the middle of its faces, and four "
            "inside. Each atom inside has lines to four neighbours. The edge of the cube is 0.543 nm. Right: the count. "
            "Eight corners with one eighth each make 1, six faces with one half each make 3, four inside make 4. "
            "Together 8.")
def silicon_cell(cell, count):
    c = cell
    parts = []
    for a, b in itertools.combinations(itertools.product((0, 1), repeat=3), 2):
        if sum(abs(i - j) for i, j in zip(a, b, strict=True)) == 1:
            u, v = np.array(seen(a)), np.array(seen(b))
            parts.append(((u[2] + v[2]) / 2 - 0.1, "edge", (u[:2], v[:2])))
    for p, q in itertools.combinations(PLACES, 2):
        if abs(math.dist(p, q) - math.sqrt(3) / 4) < 1e-6:
            u, v = np.array(seen(p)), np.array(seen(q))
            for k in range(4):
                s, t = u + (v - u) * k / 4, u + (v - u) * (k + 1) / 4
                parts.append(((s[2] + t[2]) / 2, "bond", (s[:2], t[:2])))
    for p in PLACES:
        x, y, z = seen(p)
        parts.append((z + 0.45, "atom", (x, y, KINDS[share(p)][1])))
    for _, kind, what in sorted(parts, key=lambda t: t[0]):
        if kind == "atom":
            x, y, colour = what
            c.circle((x, y), 0.3, fill=tint(colour, 0.45), color=colour, width=0.9)
        else:
            c.segment(*what, color="muted" if kind == "bond" else "ink", width=2.0 if kind == "bond" else 0.7)
    a, b = np.array(seen((0, 0, 1))[:2]), np.array(seen((1, 0, 1))[:2])
    down = np.array((-0.1, -0.62))
    c.arrow((a + b) / 2 + down, a + down, color=MARK, width=0.8)
    c.arrow((a + b) / 2 + down, b + down, color=MARK, width=0.8)
    c.label((a + b) / 2 + down, r"a=0.543\,\mathrm{nm}", pos="below", gap=0.22, color=MARK)

    c = count
    for i, (s, (words, colour)) in enumerate(KINDS.items()):
        y = 2.6 - 1.25 * i
        c.circle((0.3, y), 0.3, fill=tint(colour, 0.45), color=colour, width=0.9)
        n = TALLY[s]
        c.text((0.75, y), f"{n} {words}", pos="right", gap=0)
        part = r"\times 1" if s == 1 else rf"\times\tfrac{{1}}{{{s.denominator}}}"
        c.label((5.6, y), rf"{n}{part}={int(n * s)}", pos="left", gap=0)
    c.segment((0, -0.62), (5.6, -0.62), color="muted", width=0.7)
    c.text((0.75, -1.15), "atoms of this cell", pos="right", gap=0)
    c.label((5.6, -1.15), "8", pos="left", gap=0)
    c.view(-0.2, 5.8, -2.6, 3.6)
