"""P3, Chapter 14, fig:cou-fire-is-not-a-pump. The same coal under a closed pot of ore and inside the pot."""

from _p3_14 import (
    CARBON,
    FULL,
    GIBBS,
    METAL,
    OXYGEN,
    co,
    co2,
    figure,
    oval,
    page,
    solid,
    tint,
    words,
)

H = 3.3
POT, HEAT = "#92400E", "#BE123C"
PAINT = {"m": METAL, "o": OXYGEN, "c": CARBON}


def fire(c, x):
    """Three lumps of coal that burn, with their flames."""
    for k in range(5):
        a = x - 1.0 + 0.5 * k
        c.path([(a - 0.17, 1.35), (a, 2.0 if k % 2 else 1.8), (a + 0.17, 1.35)], closed=True, color="#EA580C", fill=tint("#EA580C", 0.5), width=0.8)
    for k in range(4):
        oval(c, (x - 0.78 + 0.52 * k, 1.18), 0.27, 0.17, CARBON, tint(CARBON, 0.35))


def pot(c, x0, x1, closed):
    c.path([(x0, 6.2), (x0, 2.75), (x1, 2.75), (x1, 6.2)], color=POT, width=3.0)
    if closed:
        c.segment((x0 - 0.2, 6.25), (x1 + 0.2, 6.25), color=POT, width=3.0)


@figure("p3-14-fire-is-not-a-pump", size=(FULL, H), kind="drawing",
        alt="Two pots over the same fire of coal. Left: the pot has a lid and holds only ore, a block of metal and oxygen atoms. Red arrows of heat go in, nothing else crosses the border, and the ore stays an ore. "
            "Right: the pot is open and coal lies between the ore. Heat goes in, carbon monoxide and carbon dioxide leave at the top, and a block of metal is left.")
def pump(c):
    page(c, FULL, H)
    for x, text, colour in ((3.2, "coal under the pot", "ink"), (10.1, "coal in the pot too", "ink")):
        words(c, (x, 8.0), text, colour=colour)
        fire(c, x)
        for dx in (-0.8, 0.0, 0.8):
            c.arrow((x + dx, 2.1), (x + dx, 3.05), color=HEAT, width=1.6)
    words(c, (5.35, 2.45), "heat", pos="right", colour=HEAT)
    pot(c, 1.4, 5.0, True)
    pot(c, 8.3, 11.9, False)
    solid(c, (2.0, 3.45), ["momomomo", "omomomom", "momomomo", "omomomom"], PAINT, 0.17)
    words(c, (3.2, 5.35), "ore, hot", size="footnotesize")
    solid(c, (8.75, 3.45), ["mmmm", "mmmm"], PAINT, 0.17)
    solid(c, (10.35, 3.45), ["momo", "omom"], PAINT, 0.17)
    solid(c, (9.35, 4.35), ["cccc", " cc"], PAINT, 0.17)
    co(c, (9.0, 5.7), 0.16, 0.6)
    co(c, (10.6, 5.5), 0.16, 2.2)
    co2(c, (9.6, 6.6), 0.16, 0.3)
    co(c, (10.9, 6.9), 0.16, 1.0)
    c.arrow((10.2, 5.9), (10.2, 7.4), color=OXYGEN, width=1.6)
    words(c, (12.1, 6.7), ["$\\ce{CO}$ and $\\ce{CO2}$", "carry the", "oxygen away"], pos="right", colour=OXYGEN, size="footnotesize")
    c.segment((6.75, 0.3), (6.75, 7.7), color="light", width=0.8)
    words(c, (3.2, 0.45), "only heat crosses, and the ore stays an ore")
    words(c, (10.1, 0.45), "oxygen has a partner, and metal is left", colour=GIBBS)
