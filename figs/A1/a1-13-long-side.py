"""A1, Chapter 13, fig:ubg-long-side. The sources as sides at right angles to the way so far."""

import math

from _a1_13 import SOURCES, STRUT, W, page, total
from chb.figlib import FULL, figure

H, K = 2.55, 7.6
ORDER = sorted(SOURCES, key=lambda s: -s[1])


@figure("a1-13-long-side", size=(FULL, H), aspect="auto", kind="drawing",
        alt="From a start a side of 0.60 goes to the right. On its end stands a side of 0.40 at a right angle, then 0.30 at a right angle to the way so far, then 0.10. The straight way from the start grows from 0.60 to 0.72, 0.78 and 0.79.")
def sides(c):
    page(c, FULL, H)
    o = (0.7, 0.7)
    p, ways = (0.0, 0.0), []
    for k, (name, u, colour) in enumerate(ORDER):
        r = math.hypot(*p)
        n = (1.0, 0.0) if k == 0 else (-p[1] / r, p[0] / r)
        q = (p[0] + u * n[0], p[1] + u * n[1])
        a, b = ((o[0] + K * t[0], o[1] + K * t[1]) for t in (p, q))
        if k:
            c.right_angle(a, o, b)
        c.segment(a, b, color=colour, width=3.0)
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        c.text(m, STRUT + f"{name} {u:.2f}", pos=("below", "right", "right", "right")[k], color=colour, gap=9 if k == 3 else 5)
        if k:
            c.segment(o, b, color="ink" if k == 3 else "muted", width=2.0 if k == 3 else 0.9, dash="solid" if k == 3 else "dashed")
        ways.append(math.hypot(*q))
        p = q
    assert [f"{w:.2f}" for w in ways] == ["0.60", "0.72", "0.78", "0.79"] and math.isclose(ways[-1], total(0.3, 0.6, 0.1, 0.4))
    c.circle(o, 0.08, n=20, fill="ink", color="ink")
    c.text((9.3, 5.6), STRUT + "the way from the start", pos="right", color="mutedtext")
    for k, (w, (name, _, _)) in enumerate(zip(ways, ORDER, strict=True)):
        y = 4.9 - 0.75 * k
        c.text((9.3, y), STRUT + ("" if k == 0 else "and ") + name, pos="right")
        c.text((W - 0.3, y), STRUT + (rf"\textbf{{{w:.2f}}}" if k == 3 else f"{w:.2f}"), pos="left")
