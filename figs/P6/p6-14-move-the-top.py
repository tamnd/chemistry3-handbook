"""P6, Chapter 14, fig:top-move-the-top. One state of the moving figure: a hill of 10 kT with four open states at its top."""

from _p6_14 import ENERGY, exp, FACTOR, FULL, GREY, line, log10, MANY, often, page, ROOM, slope, SMALL, steps, WAY, words

from chb.figlib import figure


@figure("p6-14-move-the-top", size=(FULL, 2.8), kind="energy-profile",
        alt="A smooth hill with a ladder of twenty states in the valley and a ladder of four at the top, 10 kT higher. Beside it a "
        "scale of powers of ten for the rate constant, with a mark at 5.6 times ten to the 7 in a second and a dotted mark for "
        "two states.")
def f(c):
    page(c, FULL, 2.8)
    slope(c, 0.9, 8.3, 1.2, 3.4, sharp=2.4, foot=0.7)
    steps(c, 1.1, 2.4, [1.35 + 0.055 * i for i in range(20)], color=WAY, width=0.7)
    steps(c, 3.95, 5.25, [4.75 + 0.3 * i for i in range(4)], color=MANY, width=1.4)
    line(c, (4.6, 1.2), (4.6, 4.6), width=1.6)
    words(c, 2.6, 2.0, "20 states", pos="right", size=SMALL, color=WAY)
    words(c, 5.4, 5.2, "4 states", pos="right", color=MANY)
    c.segment((2.4, 1.2), (6.9, 1.2), color=GREY, width=0.7, dash="dashed")
    c.arrow((6.6, 1.2), (6.6, 4.6), color=ENERGY, width=1.6)
    c.segment((4.7, 4.6), (6.9, 4.6), color=GREY, width=0.7, dash="dashed")
    words(c, 6.8, 3.0, "10 $kT$", pos="right", color=ENERGY)
    low, high = 2, 14
    at = lambda k: 0.9 + 5.2 * (log10(k) - low) / (high - low)
    c.arrow((10.1, 0.9), (10.1, 6.5), width=1.2)
    for p in range(low, high, 2):
        c.segment((10.0, at(10**p)), (10.1, at(10**p)), width=0.8)
        words(c, 9.9, at(10**p), f"$10^{{{p}}}$", pos="left", size=SMALL)
    k = often(ROOM) * 4 / 20 * exp(-10)
    assert f"{k:.1e}" == "5.6e+07"
    c.segment((10.1, at(k / 2)), (10.6, at(k / 2)), color=GREY, width=1.2, dash="dashed")
    c.arrow((11.0, at(k)), (10.15, at(k)), color=FACTOR, width=2.0)
    words(c, 11.1, at(k) + 0.1, "$5.6\\times10^7$", pos="right", color=FACTOR)
    words(c, 10.7, at(k / 2) - 0.32, "2 states", pos="right", size=SMALL, color=GREY)
    words(c, 9.0, 6.85, "rate constant in 1/s", pos="right", size=SMALL)
    words(c, 0.9, 6.85, "invented hill, 25 °C", pos="right", size=SMALL, color=GREY)
