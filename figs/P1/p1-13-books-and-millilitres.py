"""P1, Chapter 13, fig:gas-books-and-millilitres. Simulated readings of the home lab, and the pressure of the air from them."""

from _p1_13 import AIR, MARK, MERCURY, PUSH
from _p1_13_books import FOUND, IN, LINE, LOADS, MEANS, OUT, X, room

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert IN == [10.0, 8.3, 6.9, 5.7, 5.0] and OUT == [5.0, 6.0, 7.1, 8.9]
assert round(FOUND) == 104 and [round(v, 2) for v in MEANS] == [10, 7.7, 6.45, 5.35]


@figure("p1-13-books-and-millilitres", size=(FULL, 2.7), panels=2, kind="graph",
        alt="Two graphs of simulated readings. In (a) the volume falls from 10 mL with no books to 5 mL with 2 kg. The points of "
            "the way in lie above the curve of the law and those of the way out below it. In (b) one over the mean volume "
            "against the added pressure is a straight line, and it reaches zero at minus 104 kPa.")
def books(a, b):
    f = ph.Frame(a, (0, 2.2), (0, 11), box=(0, 0, 7.2, 5.6))
    f.axes("m", "V", "kg", "mL", [0, 0.5, 1, 1.5, 2], [0, 2, 4, 6, 8, 10], grid=False)
    f.curve(room, 0, 2.15, color=MARK, width=0.9)
    for m, v in zip(LOADS, IN, strict=True):
        a.point(f(m, v), color=PUSH, r=2.6)
    for m, v in zip(LOADS[3::-1], OUT, strict=True):
        a.point(f(m, v), color=AIR, r=2.6)
    a.text(f(0.78, 8.6), "more books", color=PUSH, pos="right")
    a.text(f(0.1, 5.2), "fewer books", color=AIR, pos="right")
    a.text(f(2.1, 3.6), "the law", color=MARK, pos="left")
    a.text(f(0.1, 0.8), "simulated", color=MERCURY, pos="right")
    g = ph.Frame(b, (-120, 112), (0, 0.22), box=(0, 0, 7.6, 5.6))
    g.axes("", "", "", "", [-100, -50, 0, 50, 100], [0, 0.05, 0.1, 0.15, 0.2], grid=False)
    b.text((3.8, -1.15), "added by the books (kPa)", pos="center")
    b.label((0, 6.3), r"1/V\ (1/\mathrm{mL})", pos="right")
    g.curve(LINE, -FOUND, 0, color=MARK, width=0.9, dash="dashed")
    g.curve(LINE, 0, 98, color=MARK, width=0.9)
    b.segment(g(0, 0), g(0, 0.21), color="muted", width=0.5, dash="dotted")
    for x, v in zip(X, MEANS, strict=True):
        b.point(g(x, 1 / v), color=PUSH, r=2.6)
    b.circle(g(-FOUND, 0), 0.17, color=MARK, width=1.1)
    b.text(g(-117, 0.078), f"−{FOUND:.0f} kPa", color=MARK, pos="right")
