"""Q1, Chapter 2, fig:box-square-drum. The functions (1,2) and (2,1) of a square box from above, with contour lines at one, three, five, seven and nine tenths."""

from _q1_02 import FILL, FULL, INK, KINETIC, MINUS, PLUS, WALL, math, np, page, text, tint

from chb.figlib import figure

H = 2.75


def contour(h, n=60):
    """The line sin(pi u) sin(pi v) = h around the middle of the unit square."""
    a = math.asin(h) / math.pi
    us = a + (1 - 2 * a) * (1 - np.cos(np.linspace(0, math.pi, n))) / 2
    low = [(u, math.asin(min(1.0, h / math.sin(math.pi * u))) / math.pi) for u in us]
    return low + [(u, 1 - v) for u, v in reversed(low)]


@figure("q1-02-square-drum", size=(FULL, H), kind="graph",
        alt="Two squares from above. In the left one a line without a dash, a node, runs across the middle: a hill with full contour lines below it and a valley with dashed lines above it. In the right one the hill is on the left and "
            "the valley on the right. A curved arrow between the squares says: a quarter turn.")
def drum(c):
    page(c, FULL, H)
    s, y0 = 4.9, 1.05
    for x0, right, name in ((0.9, False, "$(1,2)$"), (7.6, True, "$(2,1)$")):
        for half, col in ((0, PLUS), (1, MINUS)):
            for i, h in enumerate((0.1, 0.3, 0.5, 0.7, 0.9)):
                pts = [((half + v) / 2, u) if right else (u, (half + v) / 2) for u, v in contour(h)]
                pts = [(x0 + s * p, y0 + s * q) for p, q in pts]
                c.path(pts, closed=True, color=None, fill=tint(col, 0.92 - 0.12 * i), layer=FILL)
                c.path(pts, closed=True, color=col, width=1.0, dash="solid" if half == 0 else "dashed")
        c.path([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], closed=True, color=WALL, width=2.0)
        c.path([(x0 + s / 2, y0), (x0 + s / 2, y0 + s)] if right else [(x0, y0 + s / 2), (x0 + s, y0 + s / 2)], color=INK, width=1.1)
        text(c, x0 + s / 2, 0.55, name, INK, size="normalsize")
        text(c, x0 - 0.15, y0 + s / 2, "$y$", INK, "left", gap=1)
        text(c, x0 + s + 0.15, y0, "$x$", INK, "right", gap=1)
    c.path([(6.7 + 0.55 * math.cos(t), 3.5 + 0.55 * math.sin(t)) for t in np.linspace(math.pi, math.pi / 2 - 1.0, 30)], color=KINETIC, width=1.6, arrow="->")
    text(c, 6.7, 2.95, "quarter", KINETIC, "below", gap=2)
    text(c, 6.7, 2.5, "turn", KINETIC, "below", gap=2)
