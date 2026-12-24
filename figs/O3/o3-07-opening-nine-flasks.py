"""O3, Chapter 7, fig:ham-opening. Nine flasks with one ester each, one guest in each ring, and nine clocks at zero."""

from _o3_07 import FILL, FULL, OUT, PARA, clock, figure, flask, name, page, ring, say, tint

ROW = (("", "H"), ("m", "CH3"), ("p", "CH3"), ("p", "OCH3"), ("p", "F"), ("m", "Cl"), ("p", "Cl"), ("m", "NO2"), ("p", "NO2"))


@figure("o3-07-opening-nine-flasks", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Above, an ester on a benzene ring with a guest G at the far end, and a coloured spot on the carbon atom of the C=O group. Below, "
            "nine flasks in a row, each with a stop watch at zero. Their guests are none, meta CH3, para CH3, para OCH3, para F, meta Cl, "
            "para Cl, meta NO2 and para NO2.")
def opening(c):
    page(c, FULL, 3.0)
    d, at = ring(c, "ester", 4.0, 6.1, para="G", colours={24: PARA}, bond=0.66)
    c.circle(tuple(at(7)), 0.33, fill=tint(OUT, 0.6), color=None, layer=FILL)
    say(c, 3.7, 6.1, "one guest G", PARA, "left")
    c.arrow((at(7)[0] + 1.9, at(7)[1] - 1.0), (at(7)[0] + 0.33, at(7)[1] - 0.17), color=OUT, width=0.9)
    say(c, at(7)[0] + 2.0, at(7)[1] - 1.05, "hydroxide comes here", OUT, "right")
    for k, (p, g) in enumerate(ROW):
        x = 0.95 + 1.445 * k
        say(c, x, 4.0, name(p, g))
        flask(c, x, 1.85, h=1.65)
        clock(c, x, 0.75, r=0.36)
