"""P2, Chapter 11, fig:ele-iron-areas. Two steps of iron and the direct way: the areas add, the heights do not."""

from _p2_11 import electron
from _p2_11_gibbs import E_FE
from _p2_11_table import E0

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch


@figure("p2-11-iron-areas", size=(FULL, 2.8), kind="graph",
        alt="Three rectangles on a line of zero volts. One electron wide and up to plus 0.769 volt: iron three plus "
            "to iron two plus. Two electrons wide and down to minus 0.409 volt: iron two plus to iron metal. The two "
            "areas nearly cancel. On the right the direct way, three electrons wide and a thin strip of minus 0.016 "
            "volt below the line.")
def iron_areas(c):
    k, unit = 2.7, 1.45

    def box(x, z, e, a, b, words, below):
        c.path([(x, 0), (x + z * unit, 0), (x + z * unit, k * e), (x, k * e)], closed=True, width=1.1,
               fill=tint("muted", 0.8 if e > 0 else 0.55))
        for i in range(z):
            electron(c, (x + (i + 0.5) * unit, 0.24 if e < 0 else k * e + 0.24), 0.14)
        c.label((x + z * unit / 2, below), ch.tex(a) + r"\to " + ch.tex(b), pos="center")
        c.text((x + z * unit / 2, below - 0.5), words)

    c.segment((-0.7, 0), (5.2, 0), width=1.2)
    c.segment((8.4, 0), (13.4, 0), width=1.2)
    c.text((-0.85, 0), "0 V", pos="left", gap=0)
    box(0, 1, E0["Fe3"], "Fe^3+", "Fe^2+", "0.769 V", -0.45)
    box(unit + 0.3, 2, E0["Fe"], "Fe^2+", "Fe", "−0.409 V", -1.55)
    c.text((1.75 + unit, k * E0["Fe"] / 2), "$-0.818$")
    c.text((unit / 2, k * E0["Fe3"] / 2), "$+0.769$")
    c.text((6.8, 0.35), "together")
    c.arrow((6.1, 0), (7.5, 0), width=1.2)
    box(8.7, 3, E_FE, "Fe^3+", "Fe", "−0.016 V", -0.55)
    c.text((8.7 + 1.5 * unit, 1.0), "area $-0.049$, for three electrons")
