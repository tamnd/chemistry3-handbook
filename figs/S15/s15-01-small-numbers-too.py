"""S15, Chapter 1, fig:gra-small-numbers-too. The line goes on to the left of 1."""

from _s15 import MARK, ONE, TWO, page, powers

from chb.figlib import FULL, figure


@figure("s15-01-small-numbers-too", size=(FULL, 1.45), kind="graph",
        alt="A line from 0.001 to 1000 with 1 in the middle. Under the marks the powers from 10 to the minus 3 to 10 to the 3. Three steps go left from 1 and three go right.")
def both(c):
    page(c, FULL, 1.45)
    x = powers(c, 1.0, 12.0, 2.0, -3, 3, plain=True)
    for n in range(-3, 4):
        c.label((x(10.0 ** n), 0.85), f"10^{{{n}}}", pos="center", color=MARK if n == 0 else TWO if n > 0 else ONE, size="large")
    c.arrow((x(1) - 0.15, 2.45), (x(0.001), 2.45), color=ONE, width=1.3)
    c.text(((x(1) + x(0.001)) / 2, 2.5), "each step: divide by 10", pos="above", color=ONE, gap=2, size="footnotesize")
    c.arrow((x(1) + 0.15, 2.45), (x(1000), 2.45), color=TWO, width=1.3)
    c.text(((x(1) + x(1000)) / 2, 2.5), "each step: times 10", pos="above", color=TWO, gap=2, size="footnotesize")
    c.text((x(1), 0.2), "all these numbers are larger than nothing", color="mutedtext")
