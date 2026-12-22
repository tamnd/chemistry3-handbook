"""F1, Chapter 6, fig:var-prob-three-ways. Three ways of a gas from 10 L to 20 L, with the pressure over the volume."""

from _f1_06 import SURF
from _f1_06f import DOWN

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f1-06-prob-three-ways", size=(WIDE, 2.7), kind="graph",
        alt="Three curves of the pressure over the volume. All start at 2.5 bar and 10 litres. A falls fastest and ends at 0.79 bar and 20 "
            "litres. B hangs like a chain and C is a straight line, and both end at 1.25 bar and 20 litres.")
def three_ways(c):
    f = ph.Frame(c, (8, 22), (0, 3), box=(0, 0, 8.6, 5.0))
    f.axes("", "", "", "", xticks=(10, 12.5, 15, 17.5, 20), yticks=(0.5, 1.0, 1.5, 2.0, 2.5), grid=True)
    vs = [10 + 0.1 * i for i in range(101)]
    for k in "ABC":
        way = [f(v, DOWN[k](v)) for v in vs]
        c.curve(way, color=SURF, width=1.8)
        c.arrow(way[-6], way[-1], color=SURF, width=1.8)
        c.point(way[-1], r=2.2)
    c.point(f(10, 2.5), r=2.6)
    c.text(f(16.2, DOWN["A"](16.2)), "A", pos="below left", color=SURF, gap=2)
    c.text(f(14.6, DOWN["B"](14.6)), "B", pos="below left", color=SURF, gap=1)
    c.text(f(15.3, DOWN["C"](15.3)), "C", pos="above right", color=SURF, gap=2)
    c.text((4.3, -0.95), "volume (L)", pos="center")
    c.text((-0.2, 5.45), "pressure (bar)", pos="center")
