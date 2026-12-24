"""P6, Chapter 3, fig:prt-map. From the levels to the sum, and from the sum to the quantities of P3."""

from _p6_03 import ENERGY, FACTOR, FULL, MANY, WAY, arrow, card, page, words

from chb.figlib import figure


@figure("p6-03-from-q-to-everything", size=(FULL, 3.3), kind="map",
        alt="A map. From the levels an arrow with the words add the factors leads to the logarithm of Q. From there "
            "a slope against T leads to the energy, and its slope to the heat capacity. The value times minus kT "
            "is the Helmholtz energy. A slope against V leads to the pressure. The energy less A, divided by T, is "
            "the entropy.")
def f(c):
    page(c, FULL, 3.3)
    card(c, 0.3, 3.4, 2.4, 4.8, ("levels", "$E_j$"), color=WAY)
    card(c, 4.3, 3.4, 6.4, 4.8, "$\\ln Q$", color=FACTOR, width=1.4)
    card(c, 8.2, 6.1, 10.2, 7.3, "$U$", color=ENERGY)
    card(c, 11.4, 6.1, 13.2, 7.3, "$C_V$", color=ENERGY)
    card(c, 8.2, 3.5, 10.2, 4.7, "$A$", color=FACTOR)
    card(c, 8.2, 0.9, 10.2, 2.1, "$p$", color=WAY)
    card(c, 11.4, 3.5, 13.2, 4.7, "$S$", color=MANY)
    arrow(c, (2.5, 4.1), (4.2, 4.1))
    words(c, 3.35, 4.75, "add the")
    words(c, 3.35, 4.4, "factors")
    arrow(c, (5.6, 4.9), (8.1, 6.6))
    words(c, 6.55, 6.3, "slope with $T$,", pos="left")
    words(c, 6.55, 5.8, "times $kT^2$", pos="left")
    arrow(c, (6.5, 4.1), (8.1, 4.1))
    words(c, 7.25, 4.45, "times $-kT$")
    arrow(c, (5.6, 3.3), (8.1, 1.6))
    words(c, 6.55, 1.95, "slope with $V$,", pos="left")
    words(c, 6.55, 1.45, "times $kT$", pos="left")
    arrow(c, (10.3, 6.7), (11.3, 6.7))
    words(c, 10.8, 7.1, "slope")
    arrow(c, (10.0, 6.0), (11.5, 4.8))
    arrow(c, (10.3, 4.1), (11.3, 4.1))
    words(c, 12.3, 3.0, "$S = (U - A)/T$", color=MANY)
