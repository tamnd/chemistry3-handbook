"""P6, Chapter 7, fig:keq-price. The price of the bond of iodine against the number of states, at 1000 kelvin."""

from _p6_07 import ENERGY, FULL, GREY, I_BOND, MANY, R, SMALL, WAY, arrow, exp, i_states, k_i, log10, page, words

from chb.figlib import figure

T = 1000


@figure("p6-07-price-and-number", size=(FULL, 2.9), kind="energy-profile",
        alt="An upright line of powers of ten from ten to the minus 8 up to 1. An arrow goes from 1 down to 1.7 times ten to the minus 8: the "
            "price of the bond. From there an arrow goes up by a factor of 184,000 to 3.1 times ten to the minus 3: the number of states.")
def f(c):
    page(c, FULL, 2.9)
    price, number = exp(-I_BOND / (R * T)), i_states(T)
    assert f"{price:.1e} {k_i(T):.1e}" == "1.7e-08 3.1e-03" and 58 < 1e-6 / price < 61 and round(number, -3) == 184000

    def at(v):
        return 6.6 + 0.72 * log10(v)
    c.segment((2.3, at(6e-9)), (2.3, at(2)), width=0.9)
    for p in range(-8, 1, 2):
        c.segment((2.2, at(10**p)), (2.4, at(10**p)), width=0.9)
        words(c, 2.05, at(10**p), f"$10^{{{p}}}$" if p else "1", pos="left", size=SMALL)
    c.segment((2.4, at(1)), (12.9, at(1)), color=GREY, width=0.6, dash="dashed")
    words(c, 12.9, at(1) + 0.27, "$K = 1$", pos="left", size=SMALL, color=GREY)
    arrow(c, (4.0, at(1)), (4.0, at(price)), color=ENERGY, width=2.4)
    words(c, 4.25, 4.3, "the price of the bond:", pos="right", color=ENERGY)
    words(c, 4.25, 3.8, "60 million to one against", pos="right", color=ENERGY)
    c.segment((3.7, at(price)), (9.6, at(price)), color=ENERGY, width=1.0)
    arrow(c, (9.2, at(price)), (9.2, at(k_i(T))), color=MANY, width=2.4)
    words(c, 9.45, 2.7, "the number of states:", pos="right", color=MANY)
    words(c, 9.45, 2.2, "184,000 to one for", pos="right", color=MANY)
    c.segment((8.9, at(k_i(T))), (12.9, at(k_i(T))), color=WAY, width=1.6)
    words(c, 12.9, at(k_i(T)) + 0.3, "$K = 0.0031$", pos="left", color=WAY)
    words(c, 6.7, 0.25, "iodine at 1000 K", size=SMALL, color=GREY)
