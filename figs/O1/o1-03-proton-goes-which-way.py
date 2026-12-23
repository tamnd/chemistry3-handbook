"""O1, Chapter 3, fig:whe-which-way. The part of the protons that go over from equal amounts, against the difference of the two numbers."""

import numpy as np
from _o1_03 import RIGHT, WRONG, page, tint, words
from _o1_numbers import PKA

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

def part(d):
    r = 10 ** (np.asarray(d, float) / 2)                      # the square root of K
    return 100 * r / (1 + r)


assert [round(float(part(d))) for d in (0, 1, 2, 3, 4)] == [50, 76, 91, 97, 99]
D = lambda new, old: PKA[new][0] - PKA[old][0]
POINTS = [("phenol and soda", D("carbon dioxide in water", "phenol"), (-0.15, 9), "center"), ("ethanoic acid and soda", D("carbon dioxide in water", "ethanoic acid"), (0.3, -4), "right"),
          ("ethanoic acid and ammonia", D("ammonium", "ethanoic acid"), (-0.4, 11), "center")]


@figure("o1-03-proton-goes-which-way", size=(FULL, 2.7), kind="graph",
        alt="A curve in the form of an S. The difference of the two pKa values goes from -6 to 6 and the part of the protons that go over from 0 to 100 percent. "
            "The curve passes 50 percent at 0, 91 percent at 2 and 99 percent at 4. Three points lie on it: phenol and soda at -3.6 with 1.5 percent, ethanoic acid "
            "and soda at 1.6 with 86 percent, ethanoic acid and ammonia at 4.5 with 99 percent.")
def which_way(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (-6, 6), (0, 122), box=(1.5, 1.2, 12.4, 6.4))
    c.polygon([f(-6, 0), f(0, 0), f(0, 122), f(-6, 122)], fill=tint(WRONG, 0.93), color=None)
    c.polygon([f(0, 0), f(6, 0), f(6, 122), f(0, 122)], fill=tint(RIGHT, 0.93), color=None)
    f.axes(x="", y="", xticks=[-6, -4, -2, 0, 2, 4, 6], yticks=[0, 25, 50, 75, 100])
    d = np.linspace(-6, 6, 241)
    c.polyline([f(a, b) for a, b in zip(d, part(d), strict=True)], color="ink", width=1.6)
    for name, x, (dx, dy), pos in POINTS:
        y = float(part(x))
        c.circle(f(x, y), 0.11, fill="accent", color="white", width=0.6)
        words(c, *f(x + dx, y + dy), name, "accent", pos)
    words(c, *f(-3.2, 80), "most protons stay", WRONG)
    words(c, *f(3.0, 30), "most protons go", RIGHT)
    words(c, 6.95, 0.35, r"$\mathrm{p}K_\mathrm{a}$ of the new acid minus $\mathrm{p}K_\mathrm{a}$ of the old acid", "mutedtext")
    words(c, 1.7, 6.15, "percent of the protons that go", "mutedtext", "right")
