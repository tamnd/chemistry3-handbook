"""F1, Chapter 12, fig:apx-terms. The exponential for the polonium and its sums of 2, 3, 4 and 5 terms."""

from _f1_12 import EXACT, MORE, SHORT, THIRD, K, curve, partial

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LOOK = {2: SHORT, 3: MORE, 4: THIRD, 5: "ink"}      # the colour of each sum
# the first day on which each sum is wrong by more than 1 percent
OFF = [(n, next(t for t in range(1, 999) if abs(partial(K * t, n) / curve(t) - 1) > 0.01)) for n in LOOK]
assert OFF == [(2, 27), (3, 72), (4, 124), (5, 179)]


@figure("f1-12-terms", size=(FULL, 3.0), kind="graph",
        alt="The share that is left up to 400 days. The exponential falls from 1 to 0.13. The sum of two terms, a straight line, leaves it first and "
            "goes below. The sum of three terms turns up and leaves it above. The sum of four terms leaves it below, and the sum of five terms above, "
            "each later than the one before. At 100 days four dots show 0.499, 0.625, 0.604 and 0.606.")
def terms(c):
    f = ph.Frame(c, (0, 400), (0, 1.0), box=(0, 0, 18.3, 9.6))
    f.axes("t", "", r"\mathrm{d}", "", xticks=(0, 100, 200, 300, 400), yticks=(0, 0.25, 0.5, 0.75, 1), over=0.3)
    c.text((0.3, 10.1), "share that is left", pos="right", gap=0)
    c.curve(f.fn(curve, 0, 400), color=EXACT, width=3.4)
    for n, col in LOOK.items():
        end = next((t for t in range(1, 401) if not 0 <= partial(K * t, n) <= 1), 401) - 1
        c.curve(f.fn(lambda t, n=n: partial(K * t, n), 0, end), color=col, width=1.3)
        c.points([f(100, partial(100 * K, n))], color=col, r=2.6)
    c.text(f(135, 0.18), "2 terms", pos="left", gap=0, color=SHORT)
    c.text(f(330, 0.80), "3 terms", pos="left", gap=0, color=MORE)
    c.text(f(262, 0.09), "4 terms", pos="left", gap=0, color=THIRD)
    c.text(f(372, 0.42), "5 terms", pos="left", gap=0, color="ink")
    c.label(f(385, curve(385)), r"\mathrm{e}^{-kt}", pos="above", gap=5, color=EXACT)
