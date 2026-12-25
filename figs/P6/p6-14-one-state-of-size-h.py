"""P6, Chapter 14, fig:top-one-state. The sheet of place and momentum in tiles of the size h, for a heavy and a light atom."""

from _p6_14 import BACK, FACTOR, FULL, GREY, SMALL, WAY, arrow, line, page, rect, tint, words

from chb.figlib import figure


@figure("p6-14-one-state-of-size-h", size=(FULL, 3.2), kind="drawing",
        alt="Two sheets with the place to the right and the momentum upwards. Left, a heavy atom: the layer up to kT is high, and the "
        "strip that crosses is short. Right, a light atom: the layer is low and the strip long. Both strips hold eight tiles.")
def f(c):
    page(c, FULL, 3.2)
    for x0, name, high, long, s in ((1.0, "heavy atom", 8, 1, "slow, many momenta"), (7.9, "light atom", 2, 4, "fast, few momenta")):
        y0, side = 1.75, 0.5
        end = x0 + 9 * side
        arrow(c, (x0, y0), (x0 + 5.1, y0), width=1.1)
        arrow(c, (x0, y0), (x0, y0 + 4.75), width=1.1)
        for i in range(9):
            for j in range(8):
                open_ = j < high
                u, v = x0 + side * i, y0 + side * j
                strip = open_ and i >= 9 - long
                if open_:
                    rect(c, u, v, u + side, v + side, color=WAY if strip else tint(WAY, 0.2), fill=WAY, k=0.35 if strip else 0.88, width=0.6,
                         layer=BACK)
                else:
                    rect(c, u, v, u + side, v + side, color=tint(GREY, 0.75), width=0.4, layer=BACK)
        line(c, (end, y0 - 0.1), (end, y0 + 4.35))
        c.segment((x0, y0 + side * high), (end, y0 + side * high), color=FACTOR, width=1.4)
        words(c, x0 - 0.12, y0 + side * high - 0.02, "$kT$", pos="left", size=SMALL, color=FACTOR)
        words(c, x0 + 2.3, 7.45, name)
        words(c, x0 + 2.3, 6.95, s, size=SMALL, color=GREY)
        words(c, x0 + 2.2, 1.4, "place", size=SMALL)
        words(c, x0 + 0.08, 6.42, "momentum", pos="right", size=SMALL)
        words(c, x0 + 2.3, 0.75, f"in the strip: {high} high, {long} wide, {high * long} tiles", size=SMALL, color=WAY)
        assert high * long == 8
    words(c, 6.7, 0.25, "one tile has the area $h$: one state", size=SMALL)
