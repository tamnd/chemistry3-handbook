"""Q2, Chapter 12, fig:err-what-is-y. Five papers that write x plus or minus y."""
from _q2_12 import FULL, STRUT, card, figure, lines, page


@figure("q2-12-check-what-does-y-mean", size=(FULL, 3.0), kind="drawing",
        alt="Five cards with a number, a plus or minus, and a hint on its meaning: the mean error of 74 molecules known to 0.8; errors with a standard deviation of 3.4; a measured value with the uncertainty of the apparatus; the mean of a run with two halves; and an interval tested on molecules that were left out.")
def chart(c):
    page(c, FULL, 3.0)
    cards = (("A", "mean error $1.3 \\pm 0.8$", "“a longer list makes", "the second number small”"), ("B", "error $1.3 \\pm 3.4$", "“the standard deviation", "of our 74 errors”"),
             ("C", "measured $-20.9 \\pm 2.5$", "“from the balance and", "the thermometer”"), ("D", "energy $-7.0 \\pm 0.3$", "“the two halves of the run", "differ by this much”"),
             ("E", "energy $-20.2 \\pm 1.1$", "“tested by leaving", "one molecule out”"))
    for i, (n, a, b, d) in enumerate(cards):
        x = 0.1 + 4.5 * (i % 3) + (2.25 if i > 2 else 0)
        y = 4.0 if i < 3 else 0.3
        card(c, x, y, x + 4.26, y + 3.3, color="muted")
        lines(c, x + 0.35, y + 2.9, n, color="muted")
        lines(c, x + 2.13, y + 2.1, a)
        lines(c, x + 2.13, y + 1.2, b, d, step=0.5, size="footnotesize")
