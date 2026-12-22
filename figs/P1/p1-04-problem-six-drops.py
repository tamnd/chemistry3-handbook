"""P1, Chapter 4, fig:nuc-problem-six-drops. Six charges on a line, to try a comb on them. The charges are simulated: a whole
number of elementary charges each, with errors of up to about one percent."""

from _p1_04 import NEG, under

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

SIX = (4.85, 7.98, 11.29, 12.76, 17.55, 20.95)      # in 1e-19 C, simulated
E = 1.602176634
assert [round(q / E) for q in SIX] == [3, 5, 7, 8, 11, 13] and max(abs(q / E / round(q / E) - 1) for q in SIX) < 0.012


@figure("p1-04-problem-six-drops", size=(FULL, 1.05), aspect="auto", kind="graph",
        alt="Six dots on a line from 0 to 22, at 4.85, 7.98, 11.29, 12.76, 17.55 and 20.95.")
def six_drops(c):
    pl.plot_frame(c, 0, 22, 0, 2, x="", y="", xticks=tuple(range(0, 23, 2)), yticks=())
    for q in SIX:
        c.segment((q, 0), (q, 0.9), color=NEG, width=0.8)
        c.points([(q, 0.9)], color=NEG, r=2.3)
        c.text((q, 0.9), f"{q:.2f}", pos="above", gap=4)
    under(c, 11, 0, r"charge of the drop, in $10^{-19}$ C")
