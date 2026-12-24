"""P6, Chapter 3, fig:prt-balance. The price of going up against the gain of ways, at three temperatures."""

from _p6_03 import ENERGY, FULL, MANY, log, math, page, rect, words

from chb.figlib import figure


@figure("p6-03-low-energy-or-many-ways", size=(FULL, 2.8), kind="drawing",
        alt="Three balances. On the left pan lies the gap divided by kT, on the right pan ln 5, which is 1.61. At "
            "kT of 0.4 gap the left pan is lower, with 2.5. At 0.62 gap both are level, with 1.61. At 1 gap the "
            "right pan is lower, because the left has only 1.0.")
def f(c):
    page(c, FULL, 2.8)
    gain = log(5)
    assert round(gain, 2) == 1.61
    for i, (kt, s, name) in enumerate(((0.4, "0.4", "stays below"), (1 / gain, "0.62", "both alike"), (1.0, "1.0", "goes up"))):
        x, price = 2.3 + 4.4 * i, 1 / kt
        tilt = max(-0.32, min(0.32, 0.36 * (price - gain)))
        c.path([(x - 0.45, 1.5), (x + 0.45, 1.5), (x, 4.6)], closed=True, width=1.0, fill="white")
        left = (x - 1.35 * math.cos(tilt), 4.6 - 1.35 * math.sin(tilt))
        right = (x + 1.35 * math.cos(tilt), 4.6 + 1.35 * math.sin(tilt))
        c.segment(left, right, width=1.6)
        c.circle((x, 4.6), 0.08, width=0.8, fill="white")
        for (px, py), v, color in ((left, price, ENERGY), (right, gain, MANY)):
            y = py - 1.3
            c.segment((px, py), (px - 0.5, y), width=0.6)
            c.segment((px, py), (px + 0.5, y), width=0.6)
            c.segment((px - 0.6, y), (px + 0.6, y), width=1.3)
            rect(c, px - 0.35, y + 0.03, px + 0.35, y + 0.03 + 0.28 * v, color=color, fill=color, k=0.6, width=0.7)
            words(c, px, y - 0.28, f"{v:.2f}".rstrip("0") if v != 1 else "1.0", color=color)
        words(c, x, 6.6, f"$kT$ = {s} gap")
        words(c, x, 6.05, name)
    words(c, 3.4, 0.6, "left: price, gap$/kT$", color=ENERGY)
    words(c, 9.6, 0.6, "right: gain of ways, $\\ln5$", color=MANY)
