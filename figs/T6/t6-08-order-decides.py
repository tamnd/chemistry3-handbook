"""T6, Chapter 8, Section 5. Mixed tank against closed bags for three orders, at one chance."""

from _t6 import TANK, page, rect, says, tint, words
from _t6_08 import BAG, FULL, figure, same, tank_bags, tank_mixed

H = 2.75
ROWS = []
for n, m, b in ((0.5, 0.618, 0.568), (1, 0.5, 0.5), (2, 0.382, 0.404)):
    same(tank_mixed(1, n), m, 3)
    same(tank_bags(1, n), b, 3)
    ROWS.append((n, m, b))


@figure("t6-08-order-decides", size=(FULL, H), kind="graph",
        alt="Three pairs of bars for the conversion at one chance. Order one half: mixed 0.618, closed bags 0.568, so mixing wins. Order one: 0.500 and 0.500, equal. Order two: mixed 0.382, closed bags 0.404, so the bags win.")
def way(c):
    page(c, FULL, H)
    y0, up = 1.75, 5.6
    c.segment((0.8, y0), (13.0, y0), color="ink", width=1.0)
    for k, (n, m, b) in enumerate(ROWS):
        x = 1.3 + 4.15 * k
        for j, (v, colour, name) in enumerate(((m, TANK, "mixed"), (b, BAG, "bags"))):
            xx = x + 1.55 * j
            rect(c, xx, y0, xx + 1.25, y0 + up * v, colour=colour, width=1.4, fill=tint(colour, 0.7))
            words(c, xx + 0.62, y0 + up * v + 0.28, f"{v:.3f}")
            words(c, xx + 0.62, y0 + 0.3, name, colour=colour)
        words(c, x + 1.4, 1.35, ("order one half", "order one", "order two")[k])
        words(c, x + 1.4, 6.1, ("mixing helps", "no difference", "closed bags win")[k], colour="mutedtext")
    says(c, 13.3, 0.35, "computed, $X$ in a vessel with the curve of an ideal tank, one chance")
