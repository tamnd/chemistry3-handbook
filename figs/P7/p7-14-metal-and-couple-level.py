"""P7, Chapter 14, fig:abs-metal-and-couple-level. Before and after a metal and a couple touch. An invented pair."""

from _p7 import CATION, METAL, STRUT, WATER, electron, page
from _p7_14 import rung, say, tint

from chb.figlib import BACK, FULL, MARK, figure

EDGE, COUPLE = -4.3, -4.8                       # eV, invented


def y(e):
    return 6.0 + (e + 4.0) * 2.2


def metal(c, x, shift):
    """Filled levels of a metal, all of them moved by shift."""
    c.path([(x, y(EDGE - 1.35 + shift)), (x + 2.0, y(EDGE - 1.35 + shift)), (x + 2.0, y(EDGE + shift)), (x, y(EDGE + shift))], closed=True, color=None, fill=tint(METAL, 0.6))
    for k in range(1, 6):
        c.segment((x, y(EDGE - 0.24 * k + shift)), (x + 2.0, y(EDGE - 0.24 * k + shift)), width=0.5)
    rung(c, x, x + 2.0, y(EDGE + shift))


@figure("p7-14-metal-and-couple-level", size=(FULL, 2.85), kind="three-views",
        alt="Left, apart: the filled levels of a metal end above the level of a couple in water. Right, after they touched: all levels of the metal stand lower, the highest is as high as the level of the couple, and the metal carries plus signs.")
def pair(c):
    page(c, FULL, 2.85)
    for x0, title in ((0.6, "apart"), (7.4, "after they touched")):
        c.text((x0 + 2.7, 6.75), STRUT + r"\textbf{" + title + "}")
        c.path([(x0 + 2.9, 1.1), (x0 + 5.4, 1.1), (x0 + 5.4, 5.6), (x0 + 2.9, 5.6)], closed=True, color=None, fill=tint(WATER, 0.88), layer=BACK)
        rung(c, x0 + 3.2, x0 + 5.1, y(COUPLE), color="accent")
        c.text((x0 + 1.0, 0.6), STRUT + "metal")
        c.text((x0 + 4.15, 0.6), STRUT + "couple in water")
    metal(c, 0.6, 0.0)
    electron(c, 2.3, y(EDGE) + 0.14)
    c.path([(2.5, y(EDGE) + 0.14), (3.15, y(EDGE) + 0.14), (4.3, y(COUPLE) + 0.2)], arrow="->", width=1.2, color="accent")
    metal(c, 7.4, COUPLE - EDGE)
    c.segment((7.4, y(EDGE)), (9.4, y(EDGE)), dash="dashed", width=0.9)
    c.arrow((8.0, y(EDGE) - 0.05), (8.0, y(COUPLE) + 0.08), width=1.0)
    say(c, (8.1, (y(EDGE) + y(COUPLE)) / 2), "all down", gap=2)
    c.segment((9.4, y(COUPLE)), (10.6, y(COUPLE)), dash="dotted", width=0.9)
    for k in range(4):
        h = y(COUPLE) - 0.38 - 0.62 * k
        c.segment((7.02, h), (7.26, h), color=CATION, width=1.2, layer=MARK)
        c.segment((7.14, h - 0.12), (7.14, h + 0.12), color=CATION, width=1.2, layer=MARK)
    electron(c, 11.6, y(COUPLE) + 0.14)
