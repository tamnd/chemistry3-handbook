"""S15, Chapter 8, fig:yld-dirty-is-heavy-too. Salt between the grains: wet, dried without washing, and washed first."""

import math

from _s15 import MARK, STRUT, WATER, page

from chb.figlib import FULL, figure, tint
from chb.figlib import particles as pt

GRAINS = ((0.75, 1.0, 0.62), (2.35, 0.85, 0.55), (3.3, 1.75, 0.55), (0.8, 2.75, 0.6), (2.1, 2.25, 0.58), (3.15, 3.05, 0.55), (1.85, 3.45, 0.4))
IONS = (("Na+", 1.58, 1.35), ("Cl-", 1.4, 1.95), ("Na+", 2.7, 1.45), ("Cl-", 3.35, 0.95), ("Cl-", 1.45, 2.95), ("Na+", 2.62, 2.75), ("Na+", 0.45, 1.88), ("Cl-", 2.5, 3.55))


def grain(c, x, y, r):
    """A grain with corners."""
    c.path([(x + r * (1 + 0.12 * math.sin(3.1 * k + 9 * x)) * math.cos(math.radians(40 * k + 20 * x)), y + r * (1 + 0.12 * math.sin(3.1 * k + 9 * x)) * math.sin(math.radians(40 * k + 20 * x))) for k in range(9)],
           closed=True, width=0.9, fill=tint("ink", 0.86))


def crystal(c, x, y, s=0.17):
    """A small crystal of salt from four ions."""
    for i in range(2):
        for j in range(2):
            pt.molecule(c, (x + (2 * i - 1) * s * 0.75, y + (2 * j - 1) * s * 0.75), "Na+" if (i + j) % 2 else "Cl-", r=0.75 * s)


@figure("s15-08-dirty-is-heavy-too", size=(FULL, 2.0), kind="particles",
        alt="Three looks between the grains of a powder. Left, wet: water with sodium ions and chloride ions fills the space between the grains. Middle, dried without washing: the water has gone, and small crystals of salt sit between the grains. "
            "Right, washed and then dried: only the grains.")
def f(c):
    page(c, FULL, 2.0)
    for k, words in enumerate(("wet", "dried, not washed", "washed, then dried")):
        x0 = 0.25 + 4.5 * k
        c.path([(x0, 0.75), (x0 + 3.95, 0.75), (x0 + 3.95, 4.75), (x0, 4.75)], closed=True, width=0.8, color="muted", fill=tint(WATER, 0.82) if k == 0 else "white")
        for x, y, r in GRAINS:
            grain(c, x0 + x, 0.75 + y, r)
        if k == 0:
            for s, x, y in IONS:
                pt.molecule(c, (x0 + x, 0.75 + y), s, r=0.17)
        if k == 1:
            for x, y in ((1.5, 1.45), (2.75, 1.4), (1.42, 2.95), (2.62, 2.8)):
                crystal(c, x0 + x, 0.75 + y)
        c.text((x0 + 1.95, 0.4), STRUT + words)
        if k:
            c.arrow((x0 - 0.5, 2.75), (x0 - 0.06, 2.75), color=MARK, width=1.4)
