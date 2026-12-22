"""F3, Chapter 4, fig:tru-globe-three-ways. The air in the globe, with one, with the last and with both empty weighings."""

from _f3_04 import MEAN, READ, air_in_globe, deviation, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WAYS = (("one", "one empty weighing", "for all, 24 September"), ("before", "the last empty weighing", "before the filling"),
        ("both", "the mean of the one", "before and the one after"))
assert abs(mean(air_in_globe("both")) - 2.37661) < 0.00001


@figure("f3-04-globe-three-ways", size=(FULL * 0.9, 1.9), aspect="auto", kind="graph",
        alt="Three rows of seven dots on an axis from 2.3750 to 2.3775 grams. With one empty weighing for all, the dots spread over "
            "1.8 milligrams. With the last one before they spread over 1.0, and with the mean of both neighbours over 0.4.")
def globe_three_ways(c):
    f = ph.Frame(c, (2.3738, 2.3780), (0, 3))
    c.segment(f(2.3751, 0), f(2.3775, 0), width=0.6)
    for k in range(5):
        v = 2.3755 + 0.0005 * k
        c.segment(f(v, 0), f(v, -0.09), width=0.6)
        c.text(f(v, -0.32), f"{v:.4f}", pos="center", size="footnotesize")
    c.text(f(2.3763, -0.72), "mass of the air in the globe, in g", pos="center")
    for i, (way, one, two) in enumerate(WAYS):
        y = 2.55 - 0.95 * i
        values = air_in_globe(way)
        c.text(f(2.37495, y + 0.16), one, pos="left", gap=0)
        c.text(f(2.37495, y - 0.16), two, pos="left", gap=0)
        c.segment(f(min(values), y), f(max(values), y), color="muted", width=0.6)
        for v in values:
            c.point(f(v, y), color=READ, r=2.5)
        c.text(f(2.37745, y), f"$s$ = {1000 * deviation(values):.2f} mg", pos="right", gap=0, color=MEAN)
