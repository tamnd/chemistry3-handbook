"""F3, Chapter 2, fig:usi-how-far-the-mole-moved. The mass of a mole of carbon-12 as a distance from 12 g, in parts of 1e-10."""

from _f3_02 import CARBON, GOOD, POINT

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f3-02-how-far-the-mole-moved", size=(WIDE, 1.55), aspect="auto", kind="graph",
        alt="An axis from minus 10 to plus 20 parts in ten billion. A point at zero without a bar: until 2019. A point at minus 3.5 with a "
            "bar of 3.0 to each side: value of 2018. A point at plus 10.5 with a bar of 3.1: value of 2022.")
def how_far_the_mole_moved(c):
    f = ph.Frame(c, (-10, 20), (0, 3))
    c.segment(f(-10, 0), f(20, 0), width=0.7)
    for v in (-10, 0, 10, 20):
        c.segment(f(v, 0), f(v, -0.12), width=0.7)
        c.text(f(v, -0.42), f"+{v}" if v > 0 else str(v).replace("-", "−"), pos="center", size="footnotesize")
    c.text(f(5, -1.0), "distance from 12 g, in parts of 10 billion", pos="center")
    c.segment(f(0, 0), f(0, 3), color="muted", width=0.7, dash="dashed")
    for (year, d, u), y in zip(CARBON, (2.6, 1.7, 0.8), strict=True):
        colour = GOOD if year == 2014 else POINT
        if u:
            c.segment(f(d - u, y), f(d + u, y), color=colour, width=1.6)
        c.point(f(d, y), color=colour, r=2.8)
        c.text(f(-10.6, y), "until 2019" if year == 2014 else f"value of {year}", pos="left", gap=0, color=colour)
