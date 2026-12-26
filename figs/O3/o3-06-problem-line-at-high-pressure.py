"""O3, Chapter 6: problem line at high pressure."""

from _o3_06 import GREY, axes, math, measured, page, tint

from chb.figlib import FULL, figure


@figure("o3-06-problem-line-at-high-pressure", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A graph of ln of k over k at 0 against pressure with a grid. Five points at 0, 50, 100, 150 and 200 megapascal: 0, 0.29, 0.62, 0.90 "
            "and 1.22. No line is drawn.")
def problem_line_at_high_pressure(c):
    page(c, FULL, 2.4)
    at = axes(c, (2.6, 11.4, 1.2, 5.1), (0, 220), (0, 1.4), [0, 50, 100, 150, 200], [0, 0.4, 0.8, 1.2], "pressure, MPa", "$\\ln(k/k_0)$")
    for p in range(25, 221, 25):
        c.segment(at(p, 0), at(p, 1.4), color=tint(GREY, 0.75), width=0.4)
    for y in range(1, 8):
        c.segment(at(0, y / 5), at(220, y / 5), color=tint(GREY, 0.75), width=0.4)
    for p, k in zip((0, 50, 100, 150, 200), (2.00, 2.68, 3.72, 4.90, 6.80)):
        measured(c, *at(p, math.log(k / 2)), r=0.09)
