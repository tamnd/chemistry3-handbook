"""Q1, Chapter 2, fig:box-ring-must-close. A wave as a height over a ring, with three whole waves and with three and a third."""

from _q1_02 import FILL, FULL, INK, MINUS, PLUS, WALL, math, np, page, text, tint

from chb.figlib import figure

H = 2.35
A, B, UP = 2.55, 1.2, 0.6                                       # the half axes of the ring as it is seen, and the height of the wave


def over(cx, cy, t, h):
    return cx + A * math.cos(t), cy + B * math.sin(t) + UP * h


@figure("q1-02-ring-must-close", size=(FULL, H), kind="graph",
        alt="Two rings seen from the side, with a wave as a height over each one, full lines over the ring and dashed lines under it. Left, three whole waves: the end meets the beginning. Right, three and a third: at "
            "the front of the ring the end is lower than the beginning, and a gap is marked.")
def close(c):
    page(c, FULL, H)
    begin = -math.pi / 2
    for cx, n, name in ((3.3, 3, "3 waves: it closes"), (10.0, 10 / 3, "3 and a third: it does not")):
        cy = 3.2
        c.path([over(cx, cy, t, 0) for t in np.linspace(0, 2 * math.pi, 161)], color=WALL, width=1.2)
        g = lambda u, n=n: math.cos(n * u)
        cuts = [0.0] + [(k + 0.5) * math.pi / n for k in range(int(2 * n + 1)) if (k + 0.5) * math.pi / n < 2 * math.pi] + [2 * math.pi]
        for a, b in zip(cuts, cuts[1:]):
            us = np.linspace(a, b, 40)
            up = g((a + b) / 2) > 0
            col = PLUS if up else MINUS
            top = [over(cx, cy, begin + u, g(u)) for u in us]
            low = [over(cx, cy, begin + u, 0) for u in reversed(us)]
            c.path(top + low, closed=True, color=None, fill=tint(col, 0.86), layer=FILL)
            c.path(top, color=col, width=1.8, dash="solid" if up else "dashed")
        for u in (0.0, 2 * math.pi):
            c.point(over(cx, cy, begin, g(u)), color=INK, r=2.8, hollow=u > 0 and n != 3)
        if n != 3:
            c.segment(over(cx, cy, begin, 1), over(cx, cy, begin, g(2 * math.pi)), color=INK, width=0.9, dash="dotted")
            text(c, *over(cx, cy, begin, g(2 * math.pi)), "end", INK, "below", gap=4)
            text(c, *over(cx, cy, begin, 1), "beginning", INK, "above", gap=4)
        text(c, cx, 0.5, name, INK)
