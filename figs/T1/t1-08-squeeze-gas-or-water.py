"""T1, Chapter 8, Section 5. A wall comes nearer, in a gas and in a liquid."""

from _t1 import ENERGY, page, tint, words
from _t1_08 import GREY, METAL, crowd, panel, rect

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.7


@figure("t1-08-squeeze-gas-or-water", size=(FULL, H), kind="particles",
        alt="Two cylinders with a piston. In the left one are few molecules of a gas, far apart. The piston comes a long way down, and a molecule that hits it flies back faster. In the right one molecules of water lie close together, and the piston comes down by a small bit only.")
def way(c):
    page(c, FULL, H)
    for k, (name, x) in enumerate((("a gas", 3.4), ("a liquid", 10.05))):
        panel(c, x - 3.25, 0.15, x + 3.25, 6.65, name)
        x0, x1 = x - 1.35, x + 1.35
        c.path([(x0, 5.3), (x0, 0.6), (x1, 0.6), (x1, 5.3)], width=1.5)
        top, old = (2.9, 4.85) if k == 0 else (2.75, 2.95)
        rect(c, x0 + 0.03, top, x1 - 0.03, top + 0.3, fill=tint(METAL, 0.3))
        c.segment((x, top + 0.3), (x, 5.75), width=2.6)
        c.segment((x0 - 0.35, old), (x1 + 0.35, old), color=GREY, width=1.0, dash="dashed")
        if k == 0:
            c.arrow((x1 + 0.55, old), (x1 + 0.55, top), width=1.4)
        if k == 0:
            words(c, x1 + 1.2, (old + top) / 2, ["a long", "way"])
            for a, b, t in ((-0.95, 1.0, 0), (0.1, 1.35, 100), (0.95, 1.0, 220), (-0.75, 1.95, 60), (0.85, 2.05, 300)):
                pt.molecule(c, (x + a, b), "N2", r=0.16, turn=t)
            c.arrow((x - 0.72, 2.15), (x - 0.45, 2.75), color=GREY, width=1.0)
            c.arrow((x - 0.35, 2.75), (x + 0.2, 1.6), color=ENERGY, width=2.0)
            words(c, x0 - 1.0, 2.3, ["back", "faster"], colour=ENERGY)
        else:
            words(c, x1 + 1.2, old + 0.55, ["hardly", "at all"])
            crowd(c, x0 + 0.08, 0.68, x1 - 0.08, 2.7, 5, 4, r=0.16)
