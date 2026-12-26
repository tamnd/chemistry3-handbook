"""P6, Chapter 5, fig:stp-three-states. The lowest state of the electrons in nitrogen and in oxygen."""

from _p6_05 import ENERGY, FULL, GREY, R, SMALL, TEX, WAY, arrow, log, page, words

from chb.figlib import figure


@figure("p6-05-three-states-of-oxygen", size=(FULL, 2.5), kind="energy-profile",
        alt="Left, nitrogen: two electron spins point against each other, and there is one line, one state. Right, oxygen: two "
            "spins point the same way, and there are three lines close together, three states, worth R ln 3 = 9.13 joules per "
            "kelvin and mole.")
def f(c):
    page(c, FULL, 2.5)
    c.segment((6.7, 0.3), (6.7, 6.0), color=GREY, width=0.4)
    for x, g, spins, n, s, t in ((0.5, "N2", (1, -1), 1, "one state", r"$R\ln 1 = 0$"),
                                 (7.3, "O2", (1, 1), 3, "three states", r"$R\ln 3 = 9.13$ J/(K mol)")):
        words(c, x + 0.4, 5.6, TEX[g], pos="right")
        words(c, x + 1.35, 5.6, "two spins " + ("in a pair" if n == 1 else "side by side"), pos="right", size=SMALL, color=GREY)
        for i, d in enumerate(spins):
            a = x + 0.65 + 0.55 * i
            arrow(c, (a, 3.35 - 0.5 * d), (a, 3.35 + 0.5 * d), color=WAY, width=1.8)
        for i in range(n):
            y = 3.35 + 0.34 * (i - (n - 1) / 2)
            c.segment((x + 2.3, y), (x + 5.3, y), color=ENERGY, width=1.8)
        words(c, x + 3.8, 2.4, s, color=ENERGY)
        words(c, x + 2.9, 1.1, t)
    assert round(R * log(3), 2) == 9.13
    words(c, 11.1, 4.3, "nearly the same energy", size=SMALL, color=GREY)
