"""F3, Chapter 9, fig:fit-votes-of-the-points. The factor of each reading in the slope, as an arrow on a beam."""

from _f3_09 import HAND, HAND_X, LINE, READ, near

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

VOTES = [1000 * (x - HAND.xm) / HAND.sxx for x in HAND_X]      # in thousandths of (s/mg) for one second
PRINTED = [-5.0, -3.6, -0.9, 1.9, 7.6]
assert all(near(v, p, 1) for v, p in zip(VOTES, PRINTED, strict=True)) and abs(sum(VOTES)) < 1e-9


@figure("f3-09-votes-of-the-points", size=(WIDE, 2.2), kind="graph",
        alt="A level beam on a knife edge at 91.8, with five points at 42, 56, 83, 111 and 167. An arrow at each point shows "
            "what one second more at this point does to the slope: long arrows down at 42 and 56, a tiny one down at 83, "
            "a short one up at 111 and the longest one up at 167.")
def votes(c):
    f = ph.Frame(c, (30, 180), (-7, 9), box=(0, 0, 9.4, 4.4))
    c.segment(f(34, 0), f(175, 0), width=1.6)
    p = f(HAND.xm, 0)
    c.polygon([p, p + (-0.17, -0.36), p + (0.17, -0.36)], fill="light")
    c.label(p + (0, -0.95), r"\bar{x} = 91.8", pos="right", gap=3)
    for x, v, w in zip(HAND_X, VOTES, PRINTED, strict=True):
        c.arrow(f(x, 0), f(x, v), color=LINE, width=1.4)
        f.point(x, 0, color=READ, r=2.6)
        c.text(f(x, 0), str(x), pos="above" if v < 0 else "below", gap=6)
        c.text(f(x, v), f"${w:+.1f}$", pos="below" if v < 0 else "above", gap=4, color=LINE)
