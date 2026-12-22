"""E1, Chapter 1, fig:soa-fat-to-soap. A molecule of fat, cut by a strong base into glycerol and three soap ions."""

from _e1 import PLAIN, TAIL, ion, page, surfactant, tail
from _e1_01 import STRUT, tint
from _e1_ghs import pictogram

from chb.figlib import FILL, FULL, figure

COLOURS = "real"
SODIUM = "#A16207"


def piece(c, x, y0, y1):
    """The small piece of three carbon atoms, the glycerol part."""
    c.rounded_rect(x - 0.2, y0 - 0.3, x + 0.2, y1 + 0.3, 0.18, color=PLAIN, width=1.0, fill=tint(PLAIN, 0.75), layer=FILL)


@figure("e1-01-fat-to-soap", size=(FULL, 2.1), kind="story",
        alt="Left: a molecule of fat with three tails on one small piece. In the middle three sodium hydroxide, with the pictogram for corrosive, and an "
            "arrow. Right: three separate soap ions, each with a head with a minus and a tail, three sodium ions, and the small piece, which is now glycerol.")
def fat_to_soap(c):
    page(c, FULL, 2.1)
    ys = (1.6, 2.7, 3.8)
    piece(c, 0.6, ys[0], ys[-1])
    for y in ys:
        c.segment((0.8, y), (1.0, y), color=TAIL, width=1.1)
        tail(c, (1.0, y), 0, 2.5, corners=17, swing=0.09)
    c.text((2.0, 0.6), STRUT + "one molecule of fat")
    c.text((4.35, 2.7), "+", pos="center")
    pictogram(c, 5.6, 3.75, 0.72, "GHS05")
    c.label((5.6, 2.7), r"\mathrm{3\,NaOH}", pos="center")
    c.text((5.6, 2.2), STRUT + "a strong base", pos="center")
    c.arrow((6.8, 2.7), (7.8, 2.7), width=1.5)
    piece(c, 8.3, ys[0], ys[-1])
    c.text((8.3, 0.6), STRUT + "glycerol")
    for y in ys:
        ion(c, (9.45, y), r"\mathrm{Na^+}", 0.3, SODIUM)
        surfactant(c, (10.15, y), 0, length=2.5, r=0.2, corners=17, swing=0.09)
    c.text((11.3, 0.6), STRUT + "three soap ions")
