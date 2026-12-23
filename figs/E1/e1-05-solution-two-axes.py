"""E1, Chapter 5, fig:tea-sol-axes. The way of a filter pot in the plane of strength and yield, for a solution."""

from _e1_05 import HARD, page, say

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

STEPS = ((150, 2.25), (250, 2.85), (350, 3.10))
AT = [(100 * d / w, 100 * d / 15) for w, d in STEPS]
assert [(round(a, 2), round(b, 1)) for a, b in AT] == [(1.50, 15.0), (1.14, 19.0), (0.89, 20.7)]


@figure("e1-05-solution-two-axes", size=(WIDE, 2.4), kind="graph",
        alt="A plane with the strength in percent across and the yield in percent upward. Three points joined by arrows go up and to the left: 1.50 and 15.0 after 150 g, 1.14 and 19.0 "
            "after 250 g, 0.89 and 20.7 after 350 g.")
def way(c):
    page(c, WIDE, 2.4)
    f = ph.Frame(c, (0, 2), (10, 25), box=(1.0, 0.95, 7.6, 5.2))
    f.axes("", "", xticks=(0, 0.5, 1, 1.5, 2), yticks=(10, 15, 20, 25), xticklabels=("0", "0.5", "1.0", "1.5", "2.0"))
    say(c, 1.2, 5.75, "yield in percent", pos="right")
    say(c, 7.95, 0.95, "strength", pos="right")
    say(c, 7.95, 0.5, "in percent", pos="right")
    pts = [f(*q) for q in AT]
    for p, q in zip(pts, pts[1:], strict=False):
        c.arrow(p, (q[0] + 0.12 * (p[0] - q[0]), q[1] + 0.12 * (p[1] - q[1])), color=HARD, width=1.2)
    for p, (w, _) in zip(pts, STEPS, strict=True):
        c.circle(p, 0.12, color=HARD, width=0.8, fill=HARD)
        say(c, p[0] + 0.25, p[1] + 0.22, f"after {w} g", pos="right")
