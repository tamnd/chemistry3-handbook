"""A1, Chapter 13, fig:ubg-total-largest. The total when only the end point gets better."""

import math

from _a1_13 import END, STRUT, W, dot, graph, page, total
from chb.figlib import FULL, figure

H = 2.6
FLOOR = total(0.30, 0.10, 0.40)
assert f"{FLOOR:.2f}" == "0.51"


@figure("a1-13-total-against-largest", size=(FULL, H), aspect="auto", kind="graph",
        alt="The total against the uncertainty of the end point. At the right, with 0.60, the total is 0.79. With 0.30 it is 0.59. Toward zero the curve gets flat on a dashed floor at 0.51.")
def curve(c):
    page(c, FULL, H)
    f = graph(c, (0, 0.7), (0, 0.95), (1.3, 1.2, W - 0.2, 5.65), "end point, in percent", "total, in percent", [k / 10 for k in range(8)], [0, 0.2, 0.4, 0.6, 0.8])
    c.segment(f(0, FLOOR), f(0.7, FLOOR), color="muted", width=1.3, dash="dashed")
    c.text(f(0.69, 0.43), STRUT + "the floor of the three others, 0.51", pos="left", color="mutedtext")
    f.curve(lambda x: math.hypot(x, FLOOR), 0, 0.7, color=END, width=2.4)
    for x, pos in ((0.6, "above"), (0.3, "above")):
        u = math.hypot(x, FLOOR)
        dot(c, f(x, u), END, 0.12)
        c.text(f(x, u), STRUT + ("today " if x == 0.6 else "") + f"{u:.2f}", pos=pos, gap=6)
    c.arrow(f(0.56, 0.86), f(0.35, 0.70), color="ink", width=1.0)
    c.text(f(0.44, 0.84), STRUT + "twice as good", pos="left")
