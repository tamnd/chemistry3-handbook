"""P7, Chapter 1, fig:mob-two-relays. The loop in three views: a box and a meter, the two carriers, the two counts."""

from _p7 import CATION, COPPER, ELECTRON, STRUT, WATER, ZINC, electron, ion, tint

from chb.figlib import BACK, FULL, MARK, figure
from chb.figlib import particles as pt

COLOURS = "real"


def strip(c, x0, y0, x1, y1, colour):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, width=0.7, fill=tint(colour, 0.15))


def water(c, x0, y0, x1, y1):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(WATER, 0.86), layer=BACK)


@figure("p7-01-two-relays", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views of one loop. What you see: a box of liquid with a zinc strip and a copper strip, joined by a wire "
            "with a meter that shows milliamperes. What the particles do: electrons go to the right through the wire, plus "
            "ions go to the right and minus ions to the left through the liquid. What the symbols say: in one second "
            "ten electrons in the wire carry the same charge as six plus and four minus in the liquid.")
def two_relays(see, do, symbols):
    pt.three_views(see, do, symbols, height=9.4)
    water(see, 1.4, 1.3, 8.6, 4.3)
    strip(see, 1.7, 1.6, 2.3, 5.9, ZINC)
    strip(see, 7.7, 1.6, 8.3, 5.9, COPPER)
    see.path([(1.4, 5.0), (1.4, 1.3), (8.6, 1.3), (8.6, 5.0)], width=1.1)
    see.path([(2.0, 5.9), (2.0, 7.6), (8.0, 7.6), (8.0, 5.9)], width=1.0)
    see.circle((5.0, 7.6), 1.05, width=1.0, fill="white", layer=MARK)
    see.text((5.0, 7.6), "mA")
    see.text((2.6, 5.2), STRUT + "zinc", pos="right", gap=0)
    see.text((7.4, 5.2), STRUT + "copper", pos="left", gap=0)

    water(do, 1.2, 1.0, 8.8, 5.6)
    strip(do, 0.6, 1.0, 1.2, 6.6, ZINC)
    strip(do, 8.8, 1.0, 9.4, 6.6, COPPER)
    do.path([(0.9, 6.6), (0.9, 8.2), (9.1, 8.2), (9.1, 6.6)], width=1.0)
    for x in (2.2, 4.4, 6.6):
        electron(do, x, 8.2, 0.33)
        do.arrow((x + 0.45, 8.2), (x + 1.5, 8.2), color=ELECTRON, width=1.1)
    for x, y in ((2.2, 4.6), (5.0, 3.5), (3.0, 2.0)):
        ion(do, x, y, 1, 0.42)
        do.arrow((x + 0.5, y), (x + 1.7, y), color=CATION, width=1.1)
    for x, y in ((7.7, 4.6), (8.0, 2.2)):
        ion(do, x, y, -1, 0.42)
        do.arrow((x - 0.5, y), (x - 1.6, y), color="#1D4ED8", width=1.1)

    symbols.text((5, 8.2), STRUT + "in the wire")
    symbols.label((5, 6.9), r"10\ \mathrm{e^-}", pos="center")
    symbols.text((5, 5.3), STRUT + "in the liquid")
    symbols.label((5, 4.0), r"6\,(+)\ \text{and}\ 4\,(-)", pos="center")
    symbols.segment((1.4, 2.9), (8.6, 2.9), color="muted", width=0.6)
    symbols.label((5, 1.7), r"10 = 6 + 4", pos="center")
