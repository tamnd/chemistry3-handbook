"""P6, Chapter 11, fig:rdf-crystal-liquid-gas. A slice through three counted models of argon (simulated)."""

from _p6_11 import BACK, FULL, GREY, STORE, ball, page, rect, slice_of, words

from chb.figlib import figure


@figure("p6-11-crystal-liquid-gas", size=(FULL, 2.6), kind="particles",
        alt="Three square boxes of the same size. Left, the crystal at 50 kelvin: discs in even rows, each shaking a little. "
            "Middle, the liquid at 100 kelvin: as many discs nearly touching, but with no rows. Right, the gas at 150 kelvin: "
            "one or two discs in an empty box.")
def fig(c):
    page(c, FULL, 2.6)
    for x0, state, name in ((0.4, "crystal", "crystal, 50 K"), (4.93, "liquid-100", "liquid, 100 K"), (9.46, "gas", "gas, 150 K")):
        k, w = 3.6 / 2.7, 0.0
        rect(c, x0, 1.0, x0 + 3.6, 4.6, color=GREY, width=1.0, fill=STORE, k=0.95, layer=BACK)
        p = slice_of(state, 2, 0.04, 0.38) if state != "gas" else slice_of(state, 2, 0.0, 0.7)
        for x, y in p:
            if 0.17 < x < 2.53 and 0.17 < y < 2.53:
                ball(c, x0 + k * x, 1.0 + k * y, 0.17 * k)
        words(c, x0 + 1.8, 0.45, name)
    c.segment((0.4, 5.1), (0.4 + 3.6 / 2.7, 5.1), width=1.6)
    words(c, 0.55 + 3.6 / 2.7, 5.1, "1 nm", pos="right")
