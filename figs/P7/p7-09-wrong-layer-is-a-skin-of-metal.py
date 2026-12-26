"""P7, Chapter 9, fig:way-wrong-layer-is-a-skin-of-metal. The wrong picture of a skin, and the liquid as it is."""

from _p7 import GREY, STRUT, page, tint
from _p7_09 import cross, crowd, metal, partner, tick, water

from chb.figlib import FULL, figure


@figure("p7-09-wrong-layer-is-a-skin-of-metal", size=(FULL, 3.0), kind="drawing",
        alt="Two pictures of a metal with liquid beside it. Left, marked with a cross: a brown skin with a hard edge lies on the metal, and the partners are stuck in front of it. Right, marked with a tick: the same "
            "liquid goes up to the metal, and the partners get rare toward it; a dashed line marks a length.")
def skin(c):
    page(c, FULL, 3.0)
    low, high = 1.5, 6.3
    for x0 in (0.4, 7.0):
        metal(c, x0, low, x0 + 0.5, high)
        water(c, x0 + 0.5, low, x0 + 6.0, high)
    c.path([(0.9, low), (2.5, low), (2.5, high), (0.9, high)], closed=True, color="ink", width=1.3, fill=tint("#A98246", 0.45))
    c.text((1.7, (low + high) / 2), STRUT + "skin")
    for x, y in crowd(34, 2.68, low + 0.2, 6.25, high - 0.2, 0.42, 3, lambda p: 1):
        partner(c, x, y)
    for x, y in crowd(36, 7.65, low + 0.2, 12.85, high - 0.2, 0.36, 9, lambda p: min(1, 0.03 + 2.6 * p**1.5)):
        partner(c, x, y)
    c.segment((9.1, low), (9.1, high), color=GREY, width=1.1, dash="dashed")
    c.text((9.1, high), r"$\delta$", pos="above", gap=2)
    cross(c, 1.0, 0.85)
    c.text((1.35, 0.85), STRUT + "a skin holds them back", pos="right", gap=0)
    tick(c, 7.5, 0.85)
    c.text((7.85, 0.85), STRUT + "one liquid, few near the metal", pos="right", gap=0)
