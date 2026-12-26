"""M1, Chapter 1, fig:btl-bowl-of-salt-water. The same six pieces in salt water. A piece that floats is as deep in the liquid as its density says."""

from _m1_01 import BRINE, PIECES, SALT, TAP, WATER, bowl, floats, group, page, slab, words

from chb.figlib import FULL, figure

LIQUID, COLOUR = SALT, BRINE
X = {"milk bottle": 5.6, "soft lid": 8.0, "yoghurt cup": 10.4, "clear cup": 3.1, "drink bottle": 5.6, "blister pack": 7.9}


@figure("m1-01-bowl-of-salt-water", size=(FULL, 2.75), kind="apparatus",
        alt="A bowl of salt water in section. Four pieces float: from a clear cup, a milk bottle, a soft lid and a yoghurt cup. Two lie on the bottom: from a drink bottle and a blister pack.")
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
    c.arrow((3.1, 2.4), (3.1, 3.35), color="muted", dash="dashed")
    words(c, 6.73, 2.75, "salt water, 1.148 g/cm³", COLOUR)
