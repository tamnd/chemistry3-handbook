"""F2, Chapter 7, fig:cry-problem-two. Two invented solids P and Q in the same 100 g of water."""

from _f2_07_curves import BENZOIC_COLOUR, SALT_COLOUR, at, when

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

P = [(0, 5), (20, 10), (40, 20), (60, 38), (80, 70)]                 # invented
Q = [(0, 8), (20, 14), (40, 18), (60, 21), (80, 24)]                 # invented
START = {"P": 30, "Q": 10}
assert round(when(P, 30)) == 51 and 6 < when(Q, 10) < 7 and abs(at(P, when(Q, 10)) - 6.7) < 0.1


@figure("f2-07-problem-curves", size=(WIDE, 2.5), kind="graph",
        alt="Grams in 100 grams of water against temperature from 0 to 80 degrees, with invented numbers. P climbs from 5 to 70 and bends upwards. Q climbs from 8 to 24. "
            "At 80 degrees a dot for P lies at 30 grams and a dot for Q at 10 grams.")
def two(c):
    c.view(-1.6, 13.6, -1.5, 8.5)
    f = ph.Frame(c, (0, 80), (0, 70), box=(0, 0, 10.8, 7.2))
    f.axes("", "", xticks=range(0, 81, 10), yticks=range(0, 71, 10), grid=True, over=(0.3, 0.3))
    for name, rows, colour, place in (("P", P, BENZOIC_COLOUR, (70, 61)), ("Q", Q, SALT_COLOUR, (70, 26))):
        f.curve(([t for t, _ in rows], [g for _, g in rows]), color=colour)
        c.text(f(*place), name, gap=0, color=colour)
        c.circle(f(80, START[name]), 0.17, fill=colour, color=None)
        c.text(f(80, START[name]), f"{name}: {START[name]} g", pos="right", gap=8, color=colour, size="small")
    c.text((0.15, 7.95), "g in 100 g of water", pos="right", gap=0, size="small")
    c.text((10.8, -1.15), "temperature in °C", pos="left", gap=0, size="small")
