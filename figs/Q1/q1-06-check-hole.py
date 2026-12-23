"""Q1, Chapter 6, fig:spi-check-hole. For the check: the first electron was found at 0.7 of the box. Curve 2 is the one for equal spins."""

from _q1_06 import MOST, SQUARE, base, density, frame, held, page, second, text

from chb.figlib import figure

H, FIRST = 2.4, 0.7
ORDER = (1, -1, 0)
assert [second(k, FIRST)(FIRST) < 1e-20 for k in ORDER] == [False, True, False]


@figure("q1-06-check-hole", size=(MOST, H), kind="graph",
        alt="Three boxes with one curve in each. A line marks 0.7 of the length. The curve 1 is highest near the line. The curve 2 is zero at the line. The curve 3 has two equal hills.")
def check(c):
    page(c, MOST, H)
    for i, k in enumerate(ORDER):
        x = 0.45 + 4.0 * i
        f = frame(c, (0, 1), (0, 3.6), (x, 1.05, x + 3.3, 4.7))
        base(c, f, (0, 0.7, 1), words="second electron" if i == 1 else "")
        density(c, f, second(k, FIRST), SQUARE, width=2.0, fill=True)
        held(c, f, FIRST, 3.45)
        text(c, *f(0.5, 3.75), str(i + 1), pos="above", size="normalsize", gap=3)
