"""O3, Chapter 11, fig:ipr-lab-where-colour-goes. Ions of the food colour in water, and the long molecules of paprika between the chains of the oil."""

from _o3_11 import GREY, POOR, RICH, STRUT, UNDER, ion, page, shell, tint, water, words
from chb.figlib import FULL, figure


@figure("o3-11-lab-where-the-colour-goes", size=(FULL, 2.5), kind="drawing",
        alt="Two layers. In the lower layer, water, a large anion and small cations have water molecules turned round them. In the upper layer, oil, long orange zigzag chains lie between grey zigzag chains, without any charge.")
def views(c):
    page(c, FULL, 2.5)
    c.path([(0.2, 0.3), (10.4, 0.3), (10.4, 3.1), (0.2, 3.1)], closed=True, color=None, fill=tint(POOR, 0.93), layer=UNDER)
    c.path([(0.2, 3.1), (10.4, 3.1), (10.4, 6.1), (0.2, 6.1)], closed=True, color=None, fill=tint("#D97706", 0.9), layer=UNDER)
    c.segment((0.2, 3.1), (10.4, 3.1), color=GREY, width=0.8)
    for x, y, n, ink, w in ((0.5, 5.6, 16, GREY, 1.0), (5.4, 5.7, 18, GREY, 1.0), (0.8, 4.95, 28, "#C2410C", 1.8), (0.45, 4.3, 14, GREY, 1.0), (4.8, 4.25, 18, GREY, 1.0), (3.3, 3.6, 26, "#C2410C", 1.8), (0.5, 3.6, 10, GREY, 1.0)):
        c.path([(x + 0.25 * k, y + 0.09 * (-1) ** k) for k in range(n)], color=ink, width=w)
    c.rounded_rect(3.2, 1.3, 5.2, 2.1, 0.35, color=RICH, width=1.1, fill=tint(RICH, 0.7))
    c.text((4.2, 1.7), r"$2-$", color=RICH)
    for x, y in ((3.55, 2.55), (4.85, 2.55), (3.55, 0.82), (4.85, 0.82)):
        water(c, x, y, (270 if y > 2 else 90) + 52, 0.17)
    water(c, 2.72, 1.7, 52, 0.17)
    water(c, 5.68, 1.7, 180 + 52, 0.17)
    for x, y in ((1.3, 1.45), (7.6, 1.85)):
        ion(c, x, y, "+", 1, 0.26)
        shell(c, x, y, 0.62, 5, 1, 20, r=0.15)
    water(c, 9.3, 1.0, 40, 0.17)
    water(c, 9.6, 2.4, 160, 0.17)
    words(c, 10.65, 4.9, "colour of paprika:", "#C2410C")
    words(c, 10.65, 4.45, "no charge", "#C2410C")
    words(c, 10.65, 1.95, "food colour:", RICH)
    words(c, 10.65, 1.5, "ions", RICH)
    c.text((10.2, 4.95), STRUT + "oil", color="mutedtext", pos="left", gap=0)
