"""M1, Chapter 1, fig:btl-bowl-of-water. Six pieces of plastic in tap water. A piece that floats is as deep in the liquid as its density says."""

from _m1_01 import BRINE, PIECES, SALT, TAP, WATER, bowl, floats, group, page, slab, words

from chb.figlib import FULL, figure

LIQUID, COLOUR = TAP, WATER
X = {"milk bottle": 3.6, "soft lid": 6.73, "yoghurt cup": 9.86, "clear cup": 4.3, "drink bottle": 6.73, "blister pack": 9.16}


@figure("m1-01-bowl-of-water", size=(FULL, 2.75), kind="apparatus",
        alt="A bowl of tap water in section. Three pieces of plastic float: from a milk bottle, a soft lid and a yoghurt cup. Three lie on the bottom: from a clear cup, a drink bottle and a blister pack.")
def pieces(c):
    page(c, FULL, 2.75)
    top, half = bowl(c, 6.73, 1.35, 11.2, 3.3, COLOUR, full=0.74)
    for name, rho in PIECES.items():
        x, up = X[name], rho < LIQUID
        y = floats(top, rho, LIQUID, 0.42) if up else 1.35 + 0.24
        slab(c, x, y, 1.15, 0.42, group(rho))
        assert abs(x - 6.73) + 0.6 < half(y - 0.21), name
        a, b = (y + 0.25, 5.75) if up else (y - 0.25, 0.75)
        c.segment((x, a), (x, b), color="muted", width=0.6)
        words(c, x, 6.1 if up else 0.4, name)
    words(c, 6.73, 2.75, "tap water, 0.998 g/cm³", COLOUR)
