"""P2, Chapter 7, fig:cat-problem-two-enzymes. The rates of two made-up enzymes that convert the same substrate."""

from _p2_07 import MARK, YEAST

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

ENZYMES = ((10, 20, YEAST, "first"), (4, 2, MARK, "second"))     # highest rate, K_M in mmol/L


def rate(top, k, s):
    return top * s / (k + s)


assert abs(rate(10, 20, 10) - rate(4, 2, 10)) < 1e-12           # they cross at 10 mmol/L


@figure("p2-07-problem-two-enzymes", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="A graph of two rates against the concentration of the substrate from 0 to 60 mmol/L. The first enzyme has the highest "
            "rate 10 and reaches 5 at 20 mmol/L. The second has the highest rate 4 and reaches 2 at 2 mmol/L. The curves cross at 10 mmol/L.")
def problem_two_enzymes(c):
    pl.plot_frame(c, 0, 60, 0, 11, x=r"[\mathrm{S}]", y="", xunit="mmol/L", xticks=(0, 2, 10, 20, 30, 40, 50, 60),
                  yticks=(0, 2, 4, 5, 6, 8, 10))
    for top, k, colour, name in ENZYMES:
        c.segment((0, top), (60, top), color=colour, width=0.8, dash="dashed")
        c.curve([(x / 10, rate(top, k, x / 10)) for x in range(601)], color=colour, width=1.6)
    c.text((40, rate(10, 20, 40)), "first enzyme", pos="above left", color=YEAST, gap=4)
    c.text((40, rate(4, 2, 40)), "second enzyme", pos="below", color=MARK, gap=4)
    c.text((0, 11), "rate", pos="above right", gap=5)
