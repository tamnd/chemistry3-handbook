"""Q2, Chapter 6, fig:ens-from-bend. A curvature and a mass give a wavenumber, with the numbers of nitrogen."""

from _q2_06 import FULL, GREY, SHAKE, SMALL, elements, figure, num, page, pi, rect, sin, spring, words

H = 2.35
MU = 14.00307 / 2                                                    # u, half the mass of the atom of nitrogen-14
CURVE = MU * num.U * (2 * pi * num.LIGHT * 2358.57) ** 2             # N/m
assert round(CURVE) == 2295 and abs((CURVE / (MU * num.U)) ** 0.5 / (2 * pi * num.LIGHT) - 2358.57) < 0.01


@figure("q2-06-from-bend-to-wave", size=(FULL, H), kind="drawing",
        alt="Three boxes with arrows between them. The first has a steep valley, the bend of the surface, 2295 newton per metre for nitrogen. The second "
            "has two atoms on a spring, with the moving mass 7.00 u. The third has a wave, 2359 per centimetre.")
def f(c):
    page(c, H)
    for x, s in ((0.2, "the bend of the surface"), (4.85, "the mass that moves"), (9.5, "the wave")):
        rect(c, x, 1.3, x + 3.75, 5.0)
        words(c, x + 1.87, 5.42, s)
    c.path([(2.07 + t / 20, 1.95 + 2.4 * (t / 20) ** 2 / 1.0) for t in range(-20, 21)], color="ink", width=1.6)
    c.segment((0.55, 1.72), (3.6, 1.72), color=GREY, width=0.8)
    words(c, 2.07, 1.55, "distance of the atoms", size=SMALL, color=GREY)
    words(c, 2.07, 3.95, r"$E$")
    for x in (5.7, 7.75):
        elements.atom(c, (x, 3.2), "N", r=0.42, show="symbol")
    spring(c, (6.12, 3.2), (7.33, 3.2), turns=6, high=0.18)
    c.path([(9.8 + 3.15 * i / 160, 3.2 + 0.85 * sin(2 * pi * 3 * i / 160)) for i in range(161)], color=SHAKE, width=1.6)
    for x in (4.0, 8.65):
        c.arrow((x + 0.05, 3.2), (x + 0.78, 3.2), width=1.6)
    for x, s in ((2.07, "2295 N/m"), (6.72, "7.00 u"), (11.37, r"2359 cm$^{-1}$")):
        words(c, x, 0.8, s)
    words(c, 6.72, 0.25, "a stiff spring and a light mass give a high wave", size=SMALL, color=GREY)
