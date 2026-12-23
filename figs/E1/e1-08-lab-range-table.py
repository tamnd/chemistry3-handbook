"""E1, Chapter 8, fig:lau-range-table. The grams of surfactant in one dose of the three packs, from the ends of the ranges."""

from _e1 import page, tint
from _e1_08 import STRUT

from chb.figlib import BACK, FULL, figure

PACKS = (("powder for white", 75, (5, 0, 0), (15, 5, 5), "#0F6868"), ("liquid for colours", 60, (5, 5, 0), (15, 15, 5), "#B45309"), ("liquid for wool", 50, (5, 0, 0), (15, 5, 5), "#86198F"))
BARS = [(name, dose * sum(low) / 100, dose * sum(high) / 100, colour) for name, dose, low, high, colour in PACKS]
assert [(a, b) for _, a, b, _ in BARS] == [(3.75, 18.75), (6.0, 21.0), (2.5, 12.5)]
assert max(a for _, a, _, _ in BARS) < min(b for _, _, b, _ in BARS)


@figure("e1-08-lab-range-table", size=(FULL, 1.75), kind="graph",
        alt="Three bars on a scale of grams. Powder for white: 3.8 to 18.8 g. Liquid for colours: 6 to 21 g. Liquid for wool: 2.5 to 12.5 g. Between 6 and 12.5 g all three overlap.")
def ranges(c):
    page(c, FULL, 1.75)
    x0, k = 3.1, 0.42
    c.path([(x0 + 6 * k, 0.75), (x0 + 12.5 * k, 0.75), (x0 + 12.5 * k, 4.3), (x0 + 6 * k, 4.3)], closed=True, color=None, fill=tint("#6B7280", 0.85), layer=BACK)
    for g in (0, 5, 10, 15, 20):
        c.segment((x0 + k * g, 0.75), (x0 + k * g, 4.3), color="light", width=0.6)
        c.text((x0 + k * g, 0.47), str(g), size="footnotesize")
    c.text((x0 + k * 23.4, 0.47), STRUT + "grams", color="mutedtext")
    for i, (name, a, b, colour) in enumerate(BARS):
        y = 3.75 - 1.1 * i
        c.text((x0 - 0.2, y), STRUT + name, pos="left", gap=0)
        c.path([(x0 + k * a, y - 0.32), (x0 + k * b, y - 0.32), (x0 + k * b, y + 0.32), (x0 + k * a, y + 0.32)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.6))
        c.text((x0 + k * (a + b) / 2, y), STRUT + f"{a:.1f} to {b:.1f} g".replace(".0 ", " "))
