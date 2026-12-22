"""F3, Chapter 6, fig:prp-density-in-the-head. The percent of a mass, of a volume and of the density, for three cases."""

from math import hypot

from _f3_06 import MEAN, READ, SPREAD, bar

from chb.figlib import FULL, figure

CASES = ((0.1, 1.0, "1.00"), (1.0, 2.0, "2.24"), (1.0, 1.0, "1.41"))
for _m, _v, _t in CASES:
    assert f"{hypot(_m, _v):.2f}" == _t


@figure("f3-06-density-in-the-head", size=(FULL * 0.85, 1.9), panels=3, cols=3, kind="graph",
        alt="Three groups of bars for mass, volume and density, in percent. With 0.1 and 1 the density has 1.00. With 1 and 2 it has 2.24. With 1 and 1 "
            "it has 1.41.")
def density_in_the_head(cs):
    for c, (m, v, t), words in zip(cs, CASES, ("one rules", "one leads", "equal"), strict=True):
        for i, (name, u, colour) in enumerate((("mass", m, READ), ("volume", v, MEAN), ("density", hypot(m, v), SPREAD))):
            y = -0.85 * i - (0.2 if i == 2 else 0)
            bar(c, 0, y, 1.45 * u, 0.55, colour, full=i == 2)
            c.text((-0.15, y), name, pos="left", gap=0)
            c.text((1.45 * u + 0.12, y), (t if i == 2 else f"{u:g}") + r"\%", pos="right", gap=0, color=colour)
        c.segment((-1.9, -2.3), (4.6, -2.3), color="white", width=0.1)
        c.caption = words
