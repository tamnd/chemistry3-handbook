"""S15, Chapter 1, fig:gra-guess-line. A line of powers for the guess of the reader."""

from _s15 import MARK, page, powers

from chb.figlib import FULL, figure


@figure("s15-01-guess-line", size=(FULL, 1.0), kind="graph",
        alt="A line with six marks of equal distance, from 100 to 10,000,000. Each step to the right is ten times as large. An empty line below is for the guess.")
def line(c):
    page(c, FULL, 1.0)
    x = powers(c, 1.0, 12.2, 1.35, 2, 7, plain=True)
    c.text((1.0, 2.05), "grains in the bag", pos="right", color="mutedtext")
    c.arrow((x(1e4), 1.6), (x(1e5), 1.6), color=MARK, width=0.9)
    c.text(((x(1e4) + x(1e5)) / 2, 1.68), "ten times as many", pos="above", color=MARK, gap=2)
    c.text((6.6, 0.3), r"my guess: \underline{\hspace{2.6cm}} grains")
