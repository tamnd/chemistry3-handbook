"""P7, Chapter 10, fig:duk-opening-duck. A measured voltammogram without a word on it."""

from _p7 import page
from _p7_10 import split, tempo, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVE = tempo()
assert max(CURVE, key=lambda p: p[1]) == (0.6205, 52.2) or abs(max(p[1] for p in CURVE) - 52.2) < 0.1


@figure("p7-10-opening-duck", size=(FULL, 3.0), kind="graph",
        alt="A closed curve on two axes without words and numbers. From the left it runs flat, climbs to a tall round peak in the middle and falls to about four tenths of the height at the right end. "
            "There it turns and comes back below, passes the line of zero, makes a second peak that points down, and runs back to its start.")
def opening(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0.17, 0.98), (-50, 60), box=(1.2, 0.6, 12.2, 7.2))
    zero(c, f)
    there, back = split(CURVE)
    for part in (there, back):
        f.curve(([p[0] for p in part], [p[1] for p in part]), color="accent", width=2.6)
    c.arrow((1.2, 0.6), (12.4, 0.6), width=1.0)
    c.arrow((1.2, 0.6), (1.2, 7.4), width=1.0)
