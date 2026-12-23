"""Q1, Chapter 9, fig:nud-check-equal. For a check: two levels of three made-up molecules against the field."""

from _q1_09 import FULL, INK, PLUS, TOTAL, frame, line, math, page, text

from chb.figlib import figure

H = 2.5
MADE = (("A", 0.0, 0.9), ("B", 0.3, 0.9), ("C", 1.5, 0.12))        # gap, and coupling at the right end


@figure("q1-09-check-equal-levels", size=(FULL, H), kind="graph",
        alt="Three graphs A, B and C of two levels against the field. In A two straight lines start from one point. In B the two levels start a short way apart, first flat, and soon run apart as straight lines. In C they are far apart and stay flat over the whole graph.")
def equal(c):
    page(c, FULL, H)
    for i, (name, gap, reach) in enumerate(MADE):
        x0 = 0.9 + 4.35 * i
        f = frame(c, (0, 1), (-1.1, 1.1), (x0, 1.35, x0 + 3.0, 4.9))
        f.axes("", "E" if i == 0 else "", xticks=[], yticks=[], over=0.2)
        for s, col in ((1, PLUS), (-1, TOTAL)):
            line(c, f, lambda x, g=gap, r=reach, s=s: s * math.sqrt(g * g / 4 + (r * x) ** 2), 0, 1, col, 2.1)
        text(c, x0 + 1.5, 0.95, "field")
        text(c, x0 + 1.5, 0.35, name, INK)
