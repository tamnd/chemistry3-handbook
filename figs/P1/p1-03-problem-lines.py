"""P1, Chapter 3, fig:lim-problem-lines. Three amounts while 3 A + B -> 2 C runs, until A has gone."""

from _p1_03 import ACID, CO2, SODA

from chb.figlib import figure
from chb.figlib import physics as ph

LINES = (("A", 6, -3, SODA, (0.55, 5.0)), ("B", 4, -1, ACID, (0.12, 3.35)), ("C", 0, 2, CO2, (0.35, 0.45)))
END = min(n / -k for _, n, k, *_ in LINES if k < 0)
assert END == 2 and [n + k * END for _, n, k, *_ in LINES] == [0, 2, 4]


@figure("p1-03-problem-lines", size=(4.6, 2.5), kind="graph", aspect="auto",
        alt="A graph of the amounts of A, B and C in moles against the moles of times that the reaction has run, from 0 to 2. "
            "A falls in a straight line from 6 to 0. B falls from 4 to 2. C rises from 0 to 4. All three lines stop at 2.")
def problem_lines(c):
    ph.plot_frame(c, 0, 2.6, 0, 6.6, xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[0, 1, 2, 3, 4, 5, 6], x="\\mathrm{runs}", xunit="mol",
                  y="n", yunit="mol")
    for name, start, slope, colour, at in LINES:
        c.segment((0, start), (END, start + slope * END), color=colour, width=1.6)
        c.point((END, start + slope * END), color=colour, r=2.2)
        c.text(at, name, color=colour, pos="right")
