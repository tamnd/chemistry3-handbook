"""Q1, Chapter 8, fig:hli-data-lab-roots. The root of the price against the charge, for the nine ions of the lab."""

from _q1_08 import GREY, INK, IONS, MOST, RYD, frame, math, page, text

from chb.figlib import figure

H = 2.9


@figure("q1-08-data-lab-roots", size=(MOST, H), kind="graph",
        alt="The square root of the price divided by 13.606 electronvolts, against the charge of the nucleus. Nine dots from 1.34 for helium to 19.4 for calcium lie on a straight line, a little below a dashed line that starts at zero and has the slope 1.")
def roots(c):
    page(c, MOST, H)
    f = frame(c, (0, 21), (0, 21), (1.2, 0.95, 11.3, 6.45))
    f.axes("Z", r"\sqrt{I/(13.606\ \mathrm{eV})}", "", "", xticks=(0, 5, 10, 15, 20), yticks=(0, 5, 10, 15, 20), over=0.3)
    c.path([f(0, 0), f(21, 21)], color=GREY, width=1.3, dash="dashed")
    for _, z, e in IONS:
        c.point(f(z, math.sqrt(e / RYD)), r=2.6, color=INK)
    text(c, *f(14.6, 15.2), "one electron without a partner", INK, "left", gap=4)
    text(c, *f(20, math.sqrt(IONS[-1][2] / RYD)), r"$\mathrm{Ca}^{18+}$", INK, "below", gap=6)
    text(c, *f(2, math.sqrt(IONS[0][2] / RYD)), r"$\mathrm{He}$", INK, "below right", gap=3)
