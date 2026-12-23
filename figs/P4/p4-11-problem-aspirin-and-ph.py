"""P4, Chapter 11, fig:hel-problem-longest-life. The rate constant of the invented substance Z against the pH, and its three ways."""

from _p4_11 import BACK, FORWARD, GREY, WIDE, dots, frame, math, page, ph_law

from chb.figlib import figure

LG = math.log10
Z = (1.0e-7, 2.0e-3, 20, 1e-14)
assert abs(2 * Z[1] * 1e-5 + Z[0] - ph_law(5, *Z)) < 1e-15 and ph_law(5, *Z) < min(ph_law(4.9, *Z), ph_law(5.1, *Z))


@figure("p4-11-problem-aspirin-and-ph", size=(WIDE, 2.7), kind="graph",
        alt="The rate constant of Z in powers of ten against the pH from 0 to 12. The curve falls, is flat between pH 4 and pH 6, and rises. Three thin "
            "lines are its three ways: one falls, one is flat at ten to the minus seven, and one rises. The bottom is at pH 5.")
def z(c):
    page(c, WIDE, 2.7)
    f = frame(c, (0, 12), (-9, -1), (1.2, 1.05, 9.4, 6.1))
    f.axes("\\mathrm{pH}", "k'", "", "1/s", xticks=range(0, 13, 2), yticks=(-8, -6, -4, -2), over=0.3,
           yticklabels=["10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}"])
    c.segment(f(0, LG(Z[1])), f(LG(Z[1]) + 9, -9), color=FORWARD, width=0.9)
    c.segment(f(-9 + 14 - LG(Z[2]), -9), f(12, LG(Z[2]) - 2), color=BACK, width=0.9)
    c.segment(f(0, -7), f(12, -7), color=GREY, width=0.9)
    f.curve(lambda x: LG(ph_law(x, *Z)), 0, 12, color="ink", width=2.2, n=300)
    dots(c, f, [5], [LG(ph_law(5, *Z))], "ink", 2.2)
