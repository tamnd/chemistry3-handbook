"""A1, Chapter 7, fig:edt-check-ph. The conditional constant of a metal X and of calcium, for the check. X is nickel."""

from _a1_07 import CA, GREY, NI, STRUT, draw, graph, logk, page

from chb.figlib import FULL, figure

assert logk("Ni", 2.95) < 8 < logk("Ni", 3.1) and f"{logk('Ni', 14):.1f}" == "18.6" and f"{logk('Ni', 6):.1f}" == "14.0" and f"{logk('Ca', 6):.1f}" == "6.1"


@figure("a1-07-check-lowest-ph", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The logarithm of the conditional constant against the pH. The curve of the metal X crosses the dashed line at 8 near pH 3, reaches 14 at pH 6 and ends at 18.6. Calcium crosses the line at pH 7.6 and ends at 10.7.")
def check(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 14), (0, 20), (1.2, 1.1, 11.6, 5.75), range(0, 15), range(0, 21, 2), x="pH", y="$\\log_{10} K'$ with EDTA")
    c.segment(f(0, 8), f(14, 8), color=GREY, width=1.3, dash="dashed")
    for m, name, colour, dash in (("Ni", "metal X", NI, "solid"), ("Ca", "calcium", CA, "dash dot")):
        draw(c, f, [q for q in ((k / 10, logk(m, k / 10)) for k in range(141)) if q[1] >= 0], colour, 2.2, dash)
        c.text((f(14, 0)[0] + 0.2, f(0, logk(m, 14))[1]), STRUT + name, pos="right", gap=0, color=colour)
