"""F6, Chapter 13, fig:nmt-answer-pipe. Height divided by strength, and the way back to strength zero."""

from _f6_13 import FULL, GREY, INK, SLIP, Graph, figure, page, rect, say

POINTS = [(s, h / s) for s, h in ((2, 13.2), (4, 27.8), (8, 61.0))]
MX, MY = sum(x for x, _ in POINTS) / 3, sum(y for _, y in POINTS) / 3
SLOPE = sum((x - MX) * (y - MY) for x, y in POINTS) / sum((x - MX) ** 2 for x, _ in POINTS)
ZERO = MY - SLOPE * MX
assert round(ZERO, 2) == 6.26
WIDTH = 0.85 * FULL


@figure("f6-13-answer-units", size=(WIDTH, 2.45), aspect="auto", kind="graph",
        alt="A graph of height divided by strength against the strength in grams per litre. The points 6.60 at 2, 6.95 at 4 and 7.63 at 8 lie nearly on a rising line. A dashed line goes from the first point back to strength zero and meets it at "
            "6.26.")
def back(c):
    page(c, WIDTH, 2.45)
    g = Graph(c, (1.1, 1.15, 11.1, 5.5), (0, 9), (6, 8))
    g.frame([(v, f"{v:.1f}") for v in (6.0, 6.5, 7.0, 7.5, 8.0)], range(10))
    c.segment((g.x(2), g.y(ZERO + 2 * SLOPE)), (g.x(9), g.y(ZERO + 9 * SLOPE)), color=INK, width=1.4)
    c.segment((g.x(0), g.y(ZERO)), (g.x(2), g.y(ZERO + 2 * SLOPE)), color=SLIP, width=1.6, dash="dashed")
    for x, y in POINTS:
        rect(c, g.x(x) - 0.1, g.y(y) - 0.1, g.x(x) + 0.1, g.y(y) + 0.1, INK, INK, 0.4)
        say(c, g.x(x) - 0.2, g.y(y) + 0.3, f"{y + 1e-9:.2f}", pos="left")
    c.circle((g.x(0), g.y(ZERO)), 0.12, n=24, color=SLIP, fill="white", width=1.8)
    say(c, g.x(0) + 0.35, g.y(ZERO) - 0.18, f"{ZERO:.2f} at strength zero", pos="right", color=SLIP)
    say(c, 1.1, 5.85, "height divided by strength, in mm for one g/L (the axis begins at 6)", pos="right", color=GREY)
    say(c, 11.1, 0.35, "strength in g/L", pos="left", color=GREY)
