"""Q2, Chapter 7, fig:cnf-mixture-lower. Butane at 298.15 K: the two kinds of shape, the mean energy, and the Gibbs energy of the mixture."""
from _q2_07 import EXACT, FULL, GREY, HYBRID, INK, T0, XTB, R, dashes, exp, figure, lines, log, num, page, words

E = 2.76


@figure("q2-07-mixture-lies-lower", size=(FULL, 3.0), aspect="auto", kind="energy-profile",
        alt="Levels of energy above the anti shape of butane. Anti lies at 0 and carries 60 percent, two gauche shapes lie at 2.76 kJ/mol and carry 20 percent each. The mean energy of the mixture lies at 1.09. From there an arrow of 2.35 goes down to the Gibbs energy of the mixture at minus 1.25.")
def mixture(c):
    page(c, FULL, 3.0)
    z = 1 + 2 * exp(-E / (R * T0))
    mean, free = 2 * E * exp(-E / (R * T0)) / z, -R * T0 * log(z)
    assert (round(mean, 2), round(free, 2)) == (1.09, -1.25)
    at = lambda e: 2.75 + 1.35 * e  # noqa: E731
    dashes(c, (0.6, at(0)), (12.9, at(0)), width=0.7)
    for x, e, w, name, col in ((1.9, 0, 1 / z, "anti", INK), (3.9, E, (1 - 1 / z) / 2, "gauche +", INK), (5.7, E, (1 - 1 / z) / 2, "gauche −", INK)):
        c.segment((x - 0.75, at(e)), (x + 0.75, at(e)), color=col, width=2.2)
        words(c, x, at(e) + 0.35, name)
        words(c, x, at(e) - 0.38, f"{100 * w:.0f} percent", color=GREY)
    words(c, 0.45, at(0), "0", pos="left", gap=0)
    words(c, 2.95, at(E), num(E, 2), pos="left", gap=0)
    c.segment((7.6, at(mean)), (9.4, at(mean)), color=HYBRID, width=2.2)
    lines(c, 8.5, at(mean) + 0.75, "mean energy", num(mean, 2), color=HYBRID)
    c.segment((8.9, at(free)), (10.7, at(free)), color=EXACT, width=2.2)
    lines(c, 9.8, at(free) - 0.35, "the mixture", num(free, 2), color=EXACT)
    c.arrow((9.15, at(mean) - 0.08), (9.15, at(free) + 0.1), color=XTB, width=1.6)
    lines(c, 9.4, at(-0.1) - 0.1, "the entropy of the shapes:", f"T times S is {num(mean - free, 2)}", pos="right", gap=0, color=XTB)
    words(c, 0.1, 7.35, "kJ/mol above the anti shape", pos="right", gap=0, color=GREY)
