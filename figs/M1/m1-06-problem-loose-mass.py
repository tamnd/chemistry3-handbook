"""M1, Chapter 6, fig:gel-problem-loose-mass. The loose share after the gel point."""

from _m1_06 import ONE, graph, loose, page

from chb.figlib import FULL, figure


@figure("m1-06-problem-loose-mass", size=(FULL, 2.9), kind="graph",
        alt="Loose share of the mass in percent against the conversion from 0.5 to 0.9. The curve falls from 100 percent at 0.5 to 30 percent at 0.6, 8 percent at 0.7 and 1.6 percent at 0.8.")
def problem_loose_mass(c):
    page(c, FULL, 2.9)
    f = graph(c, (0.5, 0.9), (0, 100), (1.3, 1.25, 12.8, 6.6), [0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9], range(0, 101, 10), "conversion of the arms", "loose share of the mass, percent")
    c.path([f(0.5 + k / 250, 100 * ((0.5 - k / 250) / (0.5 + k / 250)) ** 3) for k in range(101)], color=ONE, width=2.2)
