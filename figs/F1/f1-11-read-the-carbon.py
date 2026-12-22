"""F1, Chapter 11, fig:cha-read-the-carbon. From the height of M+1 to the number of carbon atoms."""

from _f1_11 import HEAVY, LIGHT, STEP

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

LOW, HIGH = 0.0100 / 0.9900, 0.0112 / 0.9888                 # the share of carbon-13 at the two ends of its uncertainty
assert round(21.6 / (100 * STEP), 1) == 20.2
assert round(21.6 / (100 * HIGH), 1) == 19.1 and round(21.6 / (100 * LOW), 1) == 21.4


@figure("f1-11-read-the-carbon", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A graph of the height of M+1, in percent of M, against the number of carbon atoms from 0 to 30. It is a straight line "
            "through zero that rises by 1.07 for each carbon atom, with a narrow wedge around it. An arrow goes from the height 21.6 to the line "
            "and down to 20 carbon atoms. The wedge there reaches from 19 to 21.")
def read_the_carbon(c):
    pl.plot_frame(c, 0, 30, 0, 35, x=r"\text{carbon atoms}", y=r"\text{height of M+1, in percent of M}", xticks=(0, 5, 10, 15, 20, 25, 30), yticks=(0, 10, 20, 30))
    c.region([(0, 0), (30, 3000 * LOW), (30, 3000 * HIGH)], color=LIGHT, k=0.7, edge="none", width=0)
    c.curve([(0, 0), (30, 3000 * STEP)], color=LIGHT)
    n = 21.6 / (100 * STEP)
    c.segment((0, 21.6), (n, 21.6), color=HEAVY, width=1.4)
    c.arrow((n, 21.6), (n, 0.4), color=HEAVY, width=1.4)
    c.text((0.4, 21.6), "21.6", pos="above right", color=HEAVY)
