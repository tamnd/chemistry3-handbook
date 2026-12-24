"""S15, Chapter 10, fig:lit-three-numbers-one-line. The volume of one mole in four states on one line."""

from _s15 import MARK, page
from _s15_10 import vm, words

from chb.figlib import FULL, figure


@figure("s15-10-three-numbers-one-line", size=(FULL, 1.6), kind="graph",
        alt="A line from 22 L to 25 L. Points: 22.4 L at 0 degrees and 1.013 bar, 22.7 L at 0 degrees and 1 bar, 24.1 L at 20 degrees and 1.013 bar, 24.8 L at 25 degrees and 1 bar.")
def draw(c):
    page(c, FULL, 1.6)
    x = lambda v: 0.7 + 4.0 * (v - 22)
    c.segment((x(22), 1.95), (x(25) + 0.3, 1.95), width=1.0)
    for i in range(7):
        v = 22 + 0.5 * i
        c.segment((x(v), 1.87), (x(v), 2.03), width=0.8)
        if v == int(v):
            words(c, x(v), 1.55, f"{int(v)} L", color="mutedtext")
    for t, p, up, dx in ((0, 1.01325, False, 0.1), (0, 1, True, 0), (20, 1.01325, True, 0), (25, 1, True, 0)):
        v = vm(t, p)
        strong = (t, p) == (25, 1)
        c.segment((x(v), 1.95), (x(v), 2.45 if up else 1.2), color=MARK, width=0.8)
        c.circle((x(v), 1.95), 0.09, color=MARK, fill=MARK, width=0.5)
        words(c, x(v) + dx, 3.25 if up else 0.9, [f"{v:.1f} L", f"{t} °C, {'1' if p == 1 else '1.013'} bar"], color=MARK if strong else "ink")
