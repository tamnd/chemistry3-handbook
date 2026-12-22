"""F3, Chapter 6, fig:prp-powers. What 1 percent becomes in a power."""

from _f3_06 import MEAN, READ, SPREAD, bar

from chb.figlib import FULL, figure

ROWS = ((r"$x^3$", 3, "the volume of a ball"), (r"$x^2$", 2, "the area of a round filter"), (r"$x$", 1, "the input itself"),
        (r"$1/x$", 1, "a time from a speed"), (r"$\sqrt{x}$", 0.5, "the time of a fall"))
for _p, _t in ((3, 3.03), (2, 2.01), (-1, 0.99), (0.5, 0.50)):
    assert abs(100 * abs(1.01 ** _p - 1) - _t) < 0.006, _p


@figure("f3-06-powers", size=(FULL * 0.9, 2.2), kind="graph",
        alt="Five bars that show what an uncertainty of 1 percent in x becomes: 3 percent in the third power, 2 in the square, 1 in x itself, 1 in one "
            "over x, and 0.5 in the square root.")
def powers(c):
    for i, (name, p, words) in enumerate(ROWS):
        y = -0.95 * i
        colour = READ if p == 1 else MEAN if p > 1 else SPREAD
        bar(c, 0, y, 2.6 * p, 0.6, colour)
        c.text((-0.3, y), name, pos="left", gap=0)
        c.text((2.6 * p + 0.2, y), f"{p:g}" + r"\%", pos="right", gap=0, color=colour)
        c.text((9.4, y), words, pos="right", gap=0)
    c.segment((0, 0.5), (0, -4.3), width=0.8)
