"""P8, Chapter 8: one glass below and one above the cmc, and one more spoon for each."""

from _p8_08 import FULL, HEAD, METAL, cut, figure, glass, math, page, singles, surface, tint, words


def spoon(c, x, y):
    c.path([(x + 0.55 * math.cos(math.radians(a)), y + 0.2 * math.sin(math.radians(a))) for a in range(0, 360, 12)], closed=True, color=METAL, width=1.3, fill=tint(METAL, 0.5))
    c.segment((x + 0.5, y + 0.1), (x + 2.1, y + 0.75), color=METAL, width=2.2)
    for a in (-0.25, 0, 0.25):
        c.circle((x + a, y + 0.12), 0.09, fill=HEAD, color="white", width=0.4)


@figure("p8-08-check-drop-more", size=(12.6 / 2.54, 2.8), kind="particles",
        alt="Two glasses of water, each with a spoon of soap held over it. The left glass has 5 millimoles per litre: a loose row at the "
            "surface and five single molecules. The right one has 20 millimoles per litre: a full row at the surface, five single "
            "molecules and two balls. A question mark stands beside each.")
def drop(c):
    page(c, 12.6 / 2.54, 2.8)
    for k, x in enumerate((0.7, 7.0)):
        glass(c, x, 1.0, x + 4.8, 5.4, 4.1)
        surface(c, x + 0.15, x + 4.65, 4.1, 9 if k == 0 else 15, length=0.7, r=0.13, lean=14 if k == 0 else 5)
        spoon(c, x + 1.9, 5.95)
        words(c, x + 2.4, 0.45, ("5 mmol/L", "20 mmol/L")[k])
        words(c, x + 5.1, 4.9, "?")
        if k == 0:
            singles(c, [(x + 0.6, 1.5, 40), (x + 1.7, 2.9, 200), (x + 2.6, 1.5, 100), (x + 3.4, 2.7, 10), (x + 4.2, 1.6, 150)], length=0.6, r=0.12)
        else:
            cut(c, (x + 1.25, 2.55), 13, length=0.55, r=0.12, core=0.08)
            cut(c, (x + 3.55, 2.05), 13, length=0.55, r=0.12, core=0.08, start=70)
            singles(c, [(x + 0.4, 1.35, 10), (x + 2.35, 1.35, 100), (x + 2.35, 3.15, 20), (x + 3.4, 3.5, 170), (x + 4.45, 3.15, 100)], length=0.42, r=0.11)
