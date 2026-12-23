"""Q1, Chapter 2, fig:box-check-fifth-dye. The four dyes, computed and measured, and an empty place for one with 14 electrons."""

from _q1_02 import DYES, INK, KINETIC, frame, kuhn, page, text

from chb.figlib import figure

W, H = 4.5, 2.6


@figure("q1-02-check-fifth-dye", size=(W, H), kind="graph",
        alt="Wavelength in nanometres against the number of electrons, 6 to 14. Four filled dots are measured: 423, 557, 650 and 758. Four open squares under them are computed. Over 14 stands an empty strip with a question mark.")
def fifth(c):
    page(c, W, H)
    f = frame(c, (5, 15), (200, 1000), (1.3, 0.95, 8.7, 5.75))
    f.axes("N", r"\lambda", "", r"\mathrm{nm}", xticks=(6, 8, 10, 12, 14), yticks=(200, 400, 600, 800, 1000), over=0.3)
    for n, m in DYES:
        c.point(f(n, m), color=INK, r=2.8)
        p = f(n, kuhn(n))
        c.polygon([(p[0] + a * 0.1, p[1] + b * 0.1) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], color=KINETIC, fill="white", width=1.0)
    c.path([f(13.5, 205), f(14.5, 205), f(14.5, 1000), f(13.5, 1000)], closed=True, color=INK, width=0.7, dash="dashed")
    text(c, *f(14, 600), "?", INK, size="Large")
    text(c, *f(6.3, 900), "dot: measured", INK, "right", gap=0)
    text(c, *f(6.3, 820), "square: computed", KINETIC, "right", gap=0)
