"""O2, Chapter 1, fig:mov-count. Two wrong drawings of the addition of hydroxide to methanal, and the right one."""

import math

from _o2 import bent, cross, hook, page
from _o2_01 import fewer, frame, ink, tag
from _o2_lew import lew

from chb.figlib import FULL, figure, molecules

H = 3.0
M = molecules.mechanism("mechanisms/hydroxide-and-methanal.yaml")
HC = {"C": ("C", 0, 0), "a": ("H", 0, -1), "b": ("H", 1, 0)}


def dots(c, p, deg):
    """One lone pair of an oxygen atom at p, in the colour of the pairs of C."""
    a = math.radians(deg)
    x, y = p[0] + 0.26 * math.cos(a), p[1] + 0.26 * math.sin(a)
    for s in (-0.07, 0.07):
        c.circle((x - s * math.sin(a), y + s * math.cos(a)), 0.03, color=None, fill=ink("O"))


@figure("o2-01-count-the-bonds", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Three columns, each with a step above and what it gives below. A, with a cross: one arrow from hydroxide to carbon, and below a carbon atom with a double bond to oxygen, two H atoms, OH and a minus: five bonds. "
            "B, with a cross: an arrow from hydroxide to the oxygen atom of C=O, and below an oxygen atom with a double bond to carbon, a bond to OH, two lone pairs and a minus: five pairs. "
            "C, with a tick: two arrows, and below the carbon atom with four single bonds and the upper oxygen atom with a minus.")
def count(c):
    page(c, FULL, H)
    y, low, b = 4.75, 1.65, 0.85
    for k, x in enumerate((0.45, 4.95, 9.45)):
        if k:
            c.segment((x - 0.25, 0.3), (x - 0.25, 7.2), color="light", width=0.8)
        tag(c, "ABC"[k], x + 0.1, 7.05)
        rec = M if k == 2 else fewer(M, 1, keep=[0] if k == 0 else [])
        at, _ = frame(c, rec, 1, x + 0.2, y, pin=3, bond=b, letters=(3,))
        if k == 1:
            bent(c, at(2) + (0.25, 0.22), at(6) + (-0.27, 0.05), rise=0.32)
        c.arrow((x + 1.9, 3.75), (x + 1.9, 3.2), color="ink", width=0.8)
        (hook(c, x + 3.6, 7.05) if k == 2 else cross(c, x + 3.6, 7.05))
    for x, atoms, bonds, pairs, minus in (
            (0.55, {**HC, "O": ("O", 0, 1), "o": ("O", -1, 0), "h": ("H", -1.5, 0.866)}, [("C", "O", 2), ("C", "a", 1), ("C", "b", 1), ("C", "o", 1), ("o", "h", 1)],
             [("O", 40), ("O", 140), ("o", 180), ("o", 270)], ("C", 45, "-")),
            (4.95, {**HC, "a": ("H", -0.866, -0.5), "b": ("H", 0.866, -0.5), "O": ("O", 0, 1), "o": ("O", -1, 1), "h": ("H", -1.5, 1.866)}, [("C", "O", 2), ("C", "a", 1), ("C", "b", 1), ("O", "o", 1), ("o", "h", 1)],
             [("O", 0), ("O", 90), ("o", 180), ("o", 270)], ("O", 45, "-"))):
        spot = lew(c, atoms, bonds, (), (x + 2.1, low - (0.35 if x > 1 else 0)), b, signs=(minus,))
        for name, deg in pairs:
            dots(c, spot[name], deg)
    frame(c, M, 2, 10.45, low, pin=3, bond=b, letters=(3,))
