"""P3, Chapter 7, fig:pot-check-potassium. For a question: potassium on the way out of a cell."""

from _p3 import page
from _p3_07 import FAR, GIBBS, RT37, STOCK, log_mu, minus, words

from chb.figlib import WIDE, figure

COLOURS = "real"
RATIO = log_mu(4 / 100, RT37)
VOLT = FAR * 0.070 / 1000
assert (round(RATIO, 1), round(VOLT, 1)) == (-8.3, 6.8)


@figure("p3-07-check-potassium", size=(WIDE, 2.4), kind="energy-profile",
        alt="From a level called potassium inside, one arrow goes down by 8.3 kJ/mol for the ratio of the concentrations, and beside "
            "it another arrow goes up by 6.8 for the voltage. The level outside is not drawn.")
def check(c):
    page(c, WIDE, 2.4)
    y, k = 3.2, 0.26
    c.segment((0.5, y), (10.3, y), color="muted", width=0.7, dash="dashed")
    c.segment((0.5, y), (3.0, y), color=GIBBS, width=2.4)
    words(c, (1.75, y + 0.35), "potassium inside")
    for x, v, colour, name in ((4.6, RATIO, GIBBS, "ratio"), (7.4, VOLT, STOCK, "voltage")):
        c.arrow((x, y), (x, y + k * v), color=colour, width=2.0)
        c.text((x, y + k * v / 2), ("+" if v > 0 else "") + minus(v, 1), pos="right", color=colour, gap=5)
        words(c, (x, y + (0.35 if v < 0 else -0.35)), name, color=colour)
    words(c, (9.4, y + 0.4), "outside: ?")
    words(c, (9.4, 0.6), "kJ/mol", color="mutedtext")
