"""P6, Chapter 14, fig:top-summary. The chapter in four cards: traffic, states, price and limits."""

from _p6_14 import ENERGY, FULL, GREY, line, MANY, page, rect, slope, SMALL, steps, walker, WAY, words

from chb.figlib import figure


@figure("p6-14-summary-traffic", size=(FULL, 3.0), kind="story",
        alt="Four cards. Traffic: walkers at a red line. States: a ladder with many steps and one with few. Price: a hill with an "
        "arrow. Limits: a way that turns back, a wave that goes through a hill and an empty top.")
def f(c):
    page(c, FULL, 3.0)
    for i, (name, below) in enumerate((("traffic", "$\\Phi = \\rho\\sqrt{kT/(2\\pi m)}$"),
                                       ("states", "$q^\\ddagger$ to $q_\\mathrm{A}q_\\mathrm{B}$"),
                                       ("price", "$\\mathrm{e}^{-\\Delta E_0^\\ddagger/(RT)}$"), ("limits", "too large, too small"))):
        x = 0.15 + 3.32 * i
        rect(c, x, 0.3, x + 3.1, 7.2, color=GREY, width=0.9)
        words(c, x + 1.55, 6.7, name, color=WAY)
        words(c, x + 1.55, 0.95, below, size=SMALL)
        if i < 3:
            c.arrow((x + 3.0, 3.9), (x + 3.42, 3.9), color=GREY, width=1.4)
    for x, y in ((0.55, 2.0), (1.35, 2.0), (0.8, 4.2), (1.6, 4.2)):
        walker(c, x + 0.1, y, 1.05)
    line(c, (2.4, 1.7), (2.4, 5.8))
    words(c, 1.7, 6.1, "$kT/h$ for each state", size=SMALL)
    steps(c, 3.75, 4.85, [2.0 + 0.17 * j for j in range(14)], color=WAY, width=1.0)
    steps(c, 5.2, 6.3, [3.9, 4.45], color=MANY, width=1.4)
    words(c, 4.3, 1.6, "valley", size=SMALL)
    words(c, 5.75, 3.5, "top", size=SMALL)
    slope(c, 6.95, 9.8, 2.1, 2.7, foot=1.6)
    c.arrow((7.15, 2.15), (7.15, 4.75), color=ENERGY, width=1.8)
    c.segment((7.0, 4.8), (8.35, 4.8), color=ENERGY, width=0.7, dash="dashed")
    for y, s, color in ((5.2, "ways that return", ENERGY), (3.8, "nobody refills the top", ENERGY), (2.4, "the tunnel", WAY)):
        words(c, 11.66, y, s, size=SMALL)
        d = 0.35 if color == ENERGY else -0.35
        c.arrow((11.66, y - 0.7 - d), (11.66, y - 0.7 + d), color=color, width=1.8)
