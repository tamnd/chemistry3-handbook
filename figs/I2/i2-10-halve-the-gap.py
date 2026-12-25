"""I2, Chapter 10, fig:stb-halve. Eight halvings for 0.010 mol/L of nickel(II) and 0.10 mol/L of ammonia. The bar is where the answer can lie."""
from _i2 import STRUT, page
from _i2_10 import AMMONIA, free_from_totals, mean

from chb.figlib import FULL, figure, tint

H = 3.2
BAR, LINE = "#0E7490", "#B45309"


@figure("i2-10-halve-the-gap", size=(FULL, H), aspect="auto", kind="graph",
        alt="Eight rows. In each a bar shows where the answer can lie, and a mark in its middle is the try. The bars become half as long each time and "
            "close in on 0.0646. On the right stands if the try was too small or too large.")
def halve(c):
    page(c, FULL, H)
    x = lambda v: 2.6 + 74 * v
    low, high = 0.0, 0.10
    answer = free_from_totals(AMMONIA["Ni"], 0.010, 0.10)
    c.text((0.2, 7.55), STRUT + "try", pos="right", gap=0, color="mutedtext")
    c.text((10.5, 7.55), STRUT + "sum", pos="right", gap=0, color="mutedtext")
    c.segment((x(answer), 0.95), (x(answer), 7.25), color=LINE, width=1.2, dash="dashed")
    for k in range(8):
        y, mid = 6.9 - 0.78 * k, (low + high) / 2
        total = mid + 0.010 * mean(AMMONIA["Ni"], mid)
        big = total > 0.10
        c.polygon([(x(low), y - 0.17), (x(high), y - 0.17), (x(high), y + 0.17), (x(low), y + 0.17)], fill=tint(BAR, 0.7), color=BAR, width=0.9)
        c.segment((x(mid), y - 0.27), (x(mid), y + 0.27), color="ink", width=1.6)
        c.label((0.2, y), f"{mid:.4f}", pos="right", gap=0)
        c.label((10.5, y), f"{total:.4f}", pos="right", gap=0)
        c.text((11.75, y), STRUT + ("too much" if big else "too little"), pos="right", gap=0, color="#BE123C" if big else "#1D4ED8")
        low, high = (low, mid) if big else (mid, high)
    assert low < answer < high and round(high - low, 4) == 0.0004
    for v in (0, 0.05, 0.10):
        c.label((x(v), 0.75), "0" if v == 0 else f"{v:.2f}", pos="center", gap=0, size="footnotesize", tick=True)
    c.text((6.3, 0.25), STRUT + "free ammonia in mol/L", gap=0, color="mutedtext")
