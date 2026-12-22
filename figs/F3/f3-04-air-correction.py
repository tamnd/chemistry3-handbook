"""F3, Chapter 4, fig:tru-air-correction. The correction for the air against the density of the body."""

from math import log10

from _f3_04 import MEAN, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

AIR, STEEL = 1.2, 8000.0


def add(density):
    """What to add to a display of 100 g, in mg."""
    return 1e5 * ((1 - AIR / STEEL) / (1 - AIR / density) - 1)


BODIES = ((910, "oil", 117), (998.2, "water", 105), (2700, "aluminium", 29), (8000, "steel", 0), (19300, "gold", -9))
for _d, _, _mg in BODIES:
    assert abs(add(_d) - _mg) < 0.5, _d


@figure("f3-04-air-correction", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="A falling curve: the correction in milligrams for 100 grams against the density. It is 117 for oil, 105 for water, 29 "
            "for aluminium, zero for steel and minus 9 for gold.")
def air_correction(c):
    f = ph.Frame(c, (log10(600), log10(25000)), (-25, 190))
    c.path([f(log10(600), 190), f(log10(600), -25)], width=0.5)
    c.segment(f(log10(600), 0), f(log10(25000), 0), width=0.5)
    for k in (0, 50, 100, 150):
        c.label(f(log10(600), k), str(k), pos="left", size="footnotesize", tick=True)
    for d in (1000, 2000, 5000, 10000, 20000):
        c.segment(f(log10(d), -25), f(log10(d), -29), width=0.5)
        c.text(f(log10(d), -39), f"{d:,}".replace(",", "\u2009") if d >= 10000 else str(d), size="footnotesize", pos="center")
    c.segment(f(log10(600), -25), f(log10(25000), -25), width=0.5)
    c.text(f(log10(3900), -58), "density of the body, kg/m³", pos="center")
    c.text(f(log10(600), 203), "to add, in mg", pos="right", gap=0)
    c.path([f(log10(620) + i * 0.02, add(10 ** (log10(620) + i * 0.02))) for i in range(81)], color=READ, width=1.3)
    for d, name, mg in BODIES:
        c.point(f(log10(d), add(d)), color=MEAN, r=2.6)
        dx, y = {"oil": (0.03, 131), "water": (0.045, 106), "gold": (-0.06, 13)}.get(name, (0.03, add(d) + 13))
        c.text(f(log10(d) + dx, y), f"{name}, {mg}".replace("-", "\u2212"), pos="right", gap=0)
