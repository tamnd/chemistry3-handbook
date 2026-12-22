"""P2, Chapter 12, fig:cor-boats-and-bridges. The joint in the Statue of Liberty: as built, and a century later."""

import math

from _p2_12 import COPPER, ELECTRON, IRON, RUST, WATER, crumbs, electron, plate

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them


def joint(c, x, wet):
    """A section: the bar of iron, the sheet between, and the skin of copper. When wet, the bar has sunk onto the skin."""
    plate(c, x, 0, x + 5.2, 0.55, COPPER, 0.15)
    if not wet:
        c.path([(x + 0.5, 0.55), (x + 4.7, 0.55), (x + 4.7, 1.0), (x + 0.5, 1.0)], closed=True, width=0.4, fill="#E6DDC4",
               layer=BACK)
        c.path([(x + 0.8, 1.0), (x + 4.4, 1.0), (x + 4.4, 2.55), (x + 0.8, 2.55)], closed=True, width=0.7, fill=tint(IRON, 0.35))
        return
    c.path([(x + 1.5, 0.55), (x + 4.7, 0.55), (x + 4.7, 0.85), (x + 1.5, 0.85)], closed=True, width=0.4,
           fill=tint(WATER, 0.45), layer=BACK)
    n = 30
    under = [(x + 1.55 + 2.85 * i / n, 0.55 + 0.62 * math.sin(2.5 * i / n) ** 0.7) for i in range(n + 1)]
    c.path([*under, (x + 4.4, 0.55)], closed=True, width=0, color=None, fill=tint(WATER, 0.45), layer=BACK)
    c.path([(x + 0.8, 0.55), *under, (x + 4.4, 2.35), (x + 0.8, 2.35)], closed=True, width=0.7, fill=tint(IRON, 0.35))
    crumbs(c, x + 1.95, x + 4.3, 0.56, 0.42, colour=RUST, n=130, seed=12)
    c.path([(x + 2.3, 1.4), (x + 1.2, 1.4)], color=ELECTRON, width=1.1)
    c.arrow((x + 1.2, 1.42), (x + 1.2, 0.27), color=ELECTRON, width=1.1)
    electron(c, (x + 1.75, 1.4), 0.15)


@figure("p2-12-boats-and-bridges", size=(FULL, 2.45), kind="drawing",
        alt="Two sections of a joint. As built: a bar of iron, a dry sheet of asbestos with shellac, and the copper skin "
            "below. A century later: the sheet is gone and the bar touches the skin at its left end. Beside this end the gap "
            "holds salt water, the iron is eaten from below and rust lies in the gap. Electrons go from the iron to the "
            "copper through the place where the two touch.")
def statue(c):
    for x, words, wet in ((0, "as built", False), (7.2, "a century later", True)):
        joint(c, x, wet)
        c.text((x + 2.6, 3.0), words)
        c.text((x + 2.6, 2.1 if not wet else 1.95), "bar of iron")
        c.text((x + 2.6, 0.27), "skin of copper", color="white")
    c.text((5.35, 0.78), "dry sheet", pos="right", gap=0)
    c.text((12.55, 0.72), "salt water", pos="right", gap=0)
    c.text((12.55, 1.35), "rust", pos="right", gap=0)
    c.segment((12.5, 1.3), (11.4, 0.8), color="ink", width=0.5)
    c.text((8.4, -0.5), "here the metals touch")
    c.segment((8.4, -0.28), (8.4, 0.0), color="ink", width=0.5)
