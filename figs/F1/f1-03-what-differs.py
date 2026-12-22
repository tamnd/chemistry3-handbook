"""F1, Chapter 3, fig:bal-what-differs. What the second equation of the violet flask has and the first has not, as molecules."""

from _f1_03 import BOTTLE, FAMILY, GREEN, SHAPES, check

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them
FIRST, SECOND = FAMILY[1], FAMILY[3]
DIFF = dict(zip(BOTTLE, (b - a for a, b in zip(FIRST, SECOND, strict=True)), strict=True))
assert {k: v for k, v in DIFF.items() if v} == {"H2O2": -2, "O2": 1, "H2O": 2}
check(("H2O2", "O2", "H2O"), (-2, 1, 2), ("H", "O"))


@figure("f1-03-what-differs", size=(FULL, 2.3), kind="particles",
        alt="Peroxide, oxygen and water in the first and the second equation. First: 1 peroxide in, 3 oxygen and 4 water out. Second: 3 peroxide in, 4 oxygen "
            "and 6 water out. The two peroxide, one oxygen and two water that only the second has stand in a frame.")
def differs(c):
    cols = {"H2O2": (2.6, 1.65, 0.8), "O2": (8.2, 1.2, 0.5), "H2O": (13.9, 1.17, 0.55)}
    heads = {"H2O2": r"\mathrm{H_2O_2}\ \text{in}", "O2": r"\mathrm{O_2}\ \text{out}", "H2O": r"\mathrm{H_2O}\ \text{out}"}
    for m, (x, dx, up) in cols.items():
        j = BOTTLE.index(m)
        a, b = abs(FIRST[j]), abs(SECOND[j])
        c.label((x + dx * (b - 1) / 2, 5.6), heads[m], pos="center")
        for n, y in ((a, 4.3), (b, 2.2)):
            for k in range(n):
                ch.molecule(c, (x + dx * k, y), m, r=0.3, shapes=SHAPES)
        lo, hi = (x + dx * (a - 0.5), 2.2 - up), (x + dx * (b - 0.5), 2.2 + up)
        c.polygon([lo, (hi[0], lo[1]), hi, (lo[0], hi[1])], fill="none", color=GREEN, width=1.6)
        c.text(((lo[0] + hi[0]) / 2, 1.4), f"{b - a} more", pos="below", gap=5, color=GREEN)
    c.text((0.0, 4.3), "first", pos="right", gap=0)
    c.text((0.0, 2.2), "second", pos="right", gap=0)
    c.view(-0.2, 20.6, 0.4, 6.1)
