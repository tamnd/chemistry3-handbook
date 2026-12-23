"""A1, Chapter 7, fig:edt-lines. The conditional constant of four metals against the pH, with the line at 8."""

from _a1_07 import CA, FE, GREY, MG, STRUT, ZN, dot, draw, graph, logk, page

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ROWS = (("Fe", "Fe^3+", FE, "1.1", "dash dot"), ("Zn", "Zn^2+", ZN, "4.0", "dashed"), ("Ca", "Ca^2+", CA, "7.6", "solid"), ("Mg", "Mg^2+", MG, "9.5", "dotted"))


def lowest(m):
    a, b = 0.0, 14.0
    for _ in range(60):
        h = (a + b) / 2
        a, b = (h, b) if logk(m, h) < 8 else (a, h)
    return b


assert all(f"{lowest(m):.1f}" == p for m, _, _, p, _ in ROWS)


@figure("a1-07-conditional-lines", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The logarithm of the conditional constant against the pH from 0 to 14, for iron(III), zinc, calcium and magnesium. Four curves with the same shape, one above the other. They end at 25.1, 16.5, 10.7 and 8.8. "
            "The dashed line at 8 is crossed at pH 1.1 by iron, 4.0 by zinc, 7.6 by calcium and 9.5 by magnesium.")
def lines(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 14), (0, 26), (1.2, 1.1, 11.6, 6.5), range(0, 15, 2), range(0, 25, 4), x="pH", y="$\\log_{10} K'$ with EDTA")
    c.segment(f(0, 8), f(14, 8), color=GREY, width=1.3, dash="dashed")
    c.text((f(12.6, 0)[0], f(0, 6.7)[1]), STRUT + "line of 8", color=GREY)
    for m, ion, colour, words, dash in ROWS:
        pts = [(k / 10, logk(m, k / 10)) for k in range(141)]
        draw(c, f, [p for p in pts if p[1] >= 0], colour, 2.2, dash)
        q = f(lowest(m), 8)
        dot(c, q, colour)
        up = m == "Ca"
        c.text((q[0] + (-0.1 if up else 0.12), q[1] + (0.33 if up else -0.33)), STRUT + words, pos="left" if up else "right", gap=0, color=colour)
        c.label((f(14, 0)[0] + 0.2, f(0, logk(m, 14))[1]), ch.tex(ion), pos="right", gap=0, color=colour)
