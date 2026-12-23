"""S15, Chapter 8, fig:yld-data-lab-yields. Empty axes for the forty yields of the data lab."""

from _s15 import STRUT, page

from chb.figlib import FULL, figure

X, Y = lambda p: 1.7 + 0.11 * p, lambda n: 1.05 + 0.4 * n      # cm on the page


@figure("s15-08-data-lab-yields", size=(FULL, 2.4), kind="graph",
        alt="Empty axes with a grid. To the right the yield from 0 to 100 percent in ten places of ten percent. Up the number of yields from 0 to 10.")
def f(c):
    page(c, FULL, 2.4)
    for n in range(11):
        c.segment((X(0), Y(n)), (X(100), Y(n)), color="light", width=0.7 if n % 5 == 0 else 0.4)
        if n % 2 == 0:
            c.text((X(0) - 0.08, Y(n)), str(n), pos="left", gap=1)
    for p in range(0, 101, 10):
        c.segment((X(p), Y(0)), (X(p), Y(10)), color="light", width=0.4)
        c.segment((X(p), Y(0) - 0.1), (X(p), Y(0)), width=0.8)
        c.text((X(p), Y(0) - 0.1), str(p), pos="below", gap=1)
    c.segment((X(0), Y(0)), (X(100), Y(0)), width=1.0)
    c.segment((X(0), Y(0)), (X(0), Y(10)), width=1.0)
    c.text((X(50), 0.25), STRUT + r"yield in \%")
    c.text((X(0) - 0.6, Y(10) + 0.45), STRUT + "how many of the 40", pos="right")
