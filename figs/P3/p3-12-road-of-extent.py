"""P3, Chapter 12, fig:ext-road-of-extent. Five points on the road, and the amounts at each."""

from _p3_12 import GAS, page, tex, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
STOPS = (0, 0.25, 0.5, 0.75, 1)


@figure("p3-12-road-of-extent", size=(FULL, 2.6), kind="drawing",
        alt="A road from an extent of 0 to 1 mol with stops at 0, 0.25, 0.5, 0.75 and 1. Over each stop stand four bars for carbon "
            "monoxide, water, carbon dioxide and hydrogen. The first two shrink from 1 mol to nothing, the last two grow from nothing to 1 mol. The sum "
            "is 2 mol at each stop.")
def road_of_extent(c):
    page(c, FULL, 2.6)
    y0, k, b = 1.75, 3.2, 0.42
    for j, xi in enumerate(STOPS):
        x = 1.55 + 2.6 * j
        for i, (gas, n) in enumerate((("CO", 1 - xi), ("H2O", 1 - xi), ("CO2", xi), ("H2", xi))):
            u = x + (i - 2) * 0.5 + 0.04
            if n:
                c.path([(u, y0), (u + b, y0), (u + b, y0 + k * n), (u, y0 + k * n)], closed=True, color=GAS[gas], width=0.8,
                       fill=tint(GAS[gas], 0.5))
            if (j == 0 and i < 2) or (j == 4 and i > 1):
                c.text((u + b / 2 + (0.2 if i % 2 else -0.2), y0 + k), tex(gas), pos="above", color=GAS[gas], gap=3)
        c.segment((x - 1.0, y0), (x + 1.0, y0), width=0.8)
        c.segment((x, 1.0), (x, 1.24), width=1.0)
        c.text((x, 0.98), f"{xi:g}", pos="below", gap=3)
    c.arrow((0.7, 1.12), (12.9, 1.12), width=1.4)
    c.text((12.9, 1.12), "$\\xi$ in mol", pos="below", gap=6)
    c.segment((0.35, y0 + k), (12.9, y0 + k), color="light", width=0.7)
    words(c, (5.0, y0 + k), "1 mol", color="mutedtext", pos="above right", gap=1)
