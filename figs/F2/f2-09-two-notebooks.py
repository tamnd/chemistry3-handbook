"""F2, Chapter 9, fig:tlc-two-notebooks. Two strips of the same colours, taken out at different times."""

from _f2_09 import BLUE, YELLOW, page, span, strip

from chb.figlib import WIDE, figure

RUNS = ((52, 13, 36), (88, 22, 61))
assert all(round(b / f, 2) == 0.69 and round(a / f, 2) == 0.25 for f, a, b in RUNS)


@figure("f2-09-two-notebooks", size=(WIDE, 2.9), kind="apparatus",
        alt="Two strips. On the first the blue spot is 36 millimetres above the start line. On the second, longer one it is 61 millimetres above the start line. On both the yellow spot is lower. "
            "The wet part of the second strip reaches higher.")
def two_notebooks(c):
    page(c, WIDE, 2.9)
    k = 0.055
    for x, h, (front, a, b) in ((2.7, 86, RUNS[0]), (7.6, 122, RUNS[1])):
        p = strip(c, (x, 0.2), k, w=24, h=h, start=16, front=front, spots=[(12, a, YELLOW, 3.6), (12, b, BLUE, 3.6)], mark=False)
        span(c, x - 0.3, p(0, 0)[1], p(0, b)[1], f"{b} mm")
