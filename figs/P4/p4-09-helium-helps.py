"""P4, Chapter 9, fig:alo-helium-helps. N2O5 at 1.4 Pa, and helium is added."""

from _p4_09 import CURVE, FULL, KINF, SMALL, frame, page, ratio, real, text

from chb.figlib import figure

H = 2.6
OWN = 1.4 * 5.5                                            # Pa of nitrogen that count as much as the N2O5 itself


def k(helium):
    return KINF * real(ratio(OWN + 0.5 * helium)) * 1e4


assert (round(k(0), 1), round(k(1000)), round(k(1000) / k(0))) == (1.9, 55, 29)


@figure("p4-09-helium-helps", size=(FULL, H), kind="graph",
        alt="The constant of the opening against the pressure of the added helium, from 0 to 2000 pascals. It starts near zero and rises, first steeply and then less so. A mark at 1000 pascals of helium says 29 times.")
def helium(c):
    page(c, FULL, H)
    f = frame(c, (0, 2000), (0, 90), (1.5, 0.85, 9.6, 5.6))
    f.axes(r"p(\mathrm{He})", "k", r"\mathrm{Pa}", r"10^{-4}\,\mathrm{s}^{-1}", xticks=(0, 500, 1000, 1500, 2000), yticks=(0, 20, 40, 60, 80), over=0.3)
    f.curve(k, 0, 2000, color=CURVE, width=2.0)
    c.circle(f(0, k(0)), 0.09, n=30, color=CURVE, fill=CURVE)
    c.circle(f(1000, k(1000)), 0.09, n=30, color=CURVE, fill=CURVE)
    text(c, *f(1050, k(1000) - 6), "29 times the start", CURVE, "right", gap=2, size=SMALL)
    text(c, *f(90, 5), r"1.4 Pa of N$_2$O$_5$, no helium", CURVE, "right", gap=2, size=SMALL)
