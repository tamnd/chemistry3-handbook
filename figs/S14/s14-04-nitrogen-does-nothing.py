"""S14, Chapter 4, fig:shr-nitrogen-does-nothing. 100 molecules of dry air, and the prices of N2 and O2."""

from _s14_04 import PRICE, page, words
from chb.figlib import FULL, elements, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"
AIR = {"N2": 78, "O2": 21, "Ar": 1}
assert sum(AIR.values()) == 100


@figure("s14-04-nitrogen-does-nothing", size=(FULL, 2.45), kind="particles",
        alt="Left, a box with 78 blue molecules of nitrogen, 21 red molecules of oxygen and one ball of argon. Right, two bars: the bond "
            "in N2 costs 9.80 eV, and the bond in O2 costs 5.17 eV.")
def air(c):
    page(c, FULL, 2.45)
    box = ch.box(c, 0.2, 1.05, 8.0, 6.0)
    ch.fill(c, box, AIR, r=0.135, seed=5, show="none", gap=0.06)
    x = 0.5
    for s, n, t in (("N2", 78, "nitrogen"), ("O2", 21, "oxygen"), ("Ar", 1, "argon")):
        ch.molecule(c, (x, 0.45), s, r=0.17, show="none")
        words(c, (x + 0.35, 0.45), f"{n} {t}", size="footnotesize", pos="right")
        x += 2.75
    k, y0 = 0.42, 1.05
    for i, (b, name, s) in enumerate((("N#N", r"$\mathrm{N_2}$", "N"), ("O=O", r"$\mathrm{O_2}$", "O"))):
        u, v = 9.9 + 1.7 * i, k * PRICE[b]
        ink = elements.word_colour(s)
        c.path([(u, y0), (u + 1.0, y0), (u + 1.0, y0 + v), (u, y0 + v)], closed=True, color=ink, fill=tint(ink, 0.7), width=1.0)
        words(c, (u + 0.5, y0 + v + 0.3), f"{PRICE[b]:.2f} eV", size="footnotesize")
        words(c, (u + 0.5, 0.45), name)
    c.segment((9.5, y0), (13.0, y0), color="ink", width=1.0)
