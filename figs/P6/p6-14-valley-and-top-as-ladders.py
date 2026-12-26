"""P6, Chapter 14, fig:top-two-ladders. The open states in a valley and at the top, for a small example."""

from _p6_14 import ENERGY, exp, FULL, GREY, MANY, often, page, ROOM, SMALL, steps, WAY, words

from chb.figlib import figure


@figure("p6-14-valley-and-top-as-ladders", size=(FULL, 3.0), kind="energy-profile",
        alt="Two ladders of levels. On the left the valley with many close levels and twenty open states. On the right, higher by 10 "
        "kT, the top with wider steps and two open states. An arrow marks the height between the two lowest levels.")
def f(c):
    page(c, FULL, 3.0)
    y0, high = 1.3, 3.7
    steps(c, 1.4, 5.0, [y0 + 0.13 * i for i in range(17)], color=WAY, width=1.0)
    steps(c, 8.0, 11.0, [y0 + high + 0.62 * i for i in range(4)], color=MANY, width=1.3)
    c.segment((5.0, y0), (12.0, y0), color=GREY, width=0.8, dash="dashed")
    c.segment((7.4, y0 + high), (8.0, y0 + high), color=GREY, width=0.8, dash="dashed")
    c.arrow((7.6, y0), (7.6, y0 + high), color=ENERGY, width=1.8)
    words(c, 7.4, y0 + high / 2, "$\\Delta E_0^\\ddagger = 10\\,kT$", pos="left", color=ENERGY)
    words(c, 3.2, 4.15, "$q_\\mathrm{A} = 20$ open states", color=WAY)
    words(c, 3.2, 0.75, "valley")
    words(c, 11.2, y0 + high + 0.9, "$q^\\ddagger = 2$", pos="right", color=MANY)
    words(c, 9.5, 4.4, "top")
    words(c, 12.05, y0, "one floor", pos="right", size=SMALL, color=GREY)
    p = 2 / 20 * exp(-10)
    assert f"{p:.1e}" == "4.5e-06" and f"{often(ROOM) * p:.1e}" == "2.8e+07"
    words(c, 8.1, 3.35, "share at the top", pos="right", size=SMALL)
    words(c, 8.1, 2.8, "$\\frac{2}{20}\\times\\mathrm{e}^{-10} = 4.5\\times10^{-6}$", pos="right")
    words(c, 0.4, 7.1, "invented levels", pos="right", size=SMALL, color=GREY)
