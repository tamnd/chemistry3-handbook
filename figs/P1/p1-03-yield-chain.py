"""P1, Chapter 3, fig:lim-yield-chain. What is left after a number of steps with the same yield."""

from _p1_03 import ACID, CO2, SODA

from chb.figlib import figure
from chb.figlib import physics as ph

STEPS = range(11)
CHAINS = ((0.95, CO2, "95 \\% in each step", (6.0, 80)), (0.80, SODA, "80 \\% in each step", (5.2, 41)), (0.60, ACID, "60 \\% in each step", (0.15, 9)))
assert [round(100 * y ** 5) for y, *_ in CHAINS] == [77, 33, 8] and round(100 * 0.95 ** 10) == 60 and 0.6 ** 10 < 0.01

ALT = ("A graph of what is left, in percent, after 0 to 10 steps. With 95 percent in each step 77 percent are left after "
       "five steps and 60 after ten. With 80 percent it is 33 and 11, and with 60 percent it is 8 and less than 1.")


@figure("p1-03-yield-chain", size=(4.6, 2.5), alt=ALT, kind="graph", aspect="auto")
def yield_chain(c):
    ph.plot_frame(c, 0, 10.6, 0, 108, xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 20, 40, 60, 80, 100], x="\\mathrm{steps}",
                  y="\\mathrm{left}", yunit="\\%")
    c.path([(5, 0), (5, 100)], color="muted", dash="dashed", width=0.8)
    for y, colour, words, at in CHAINS:
        c.path([(n, 100 * y ** n) for n in STEPS], color=colour, width=0.9)
        c.points([(n, 100 * y ** n) for n in STEPS], color=colour)
        c.text(at, words, color=colour, pos="right")
