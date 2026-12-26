"""O3, Chapter 5, fig:hid-check-which. Two runs of one reaction on a logarithmic scale: a straight one, and one that bends upwards."""

from _o3 import STRUT
from _o3_05 import INKS, dots, graph, lg, math, model, np, page

from chb.figlib import FULL, figure


@figure("o3-05-check-which-in-excess", size=(FULL, 2.1), kind="graph",
        alt="Two runs on a logarithmic scale. Run 1 falls on a straight line. Run 2 starts in the same way and then bends upwards.")
def views(c):
    page(c, FULL, 2.1)
    f = graph(c, (1.7, 1.3, 9.6, 4.35), (0, 500), (-2, 0), "time, s", "part of A that is left", (0, 100, 200, 300, 400, 500),
              (-2, lg(0.05), lg(0.2), lg(0.5), 0), None, ["0.01", "0.05", "0.2", "0.5", "1"])
    rate = 0.0085
    ts = np.linspace(0, 500, 101)
    f.curve((ts, -rate * ts / math.log(10)), color=INKS[1], width=1.4)
    # equal amounts of A and B with the same first slope: part left = 1/(1 + rate t)
    f.curve((ts, -np.log10(1 + rate * ts)), color=INKS[2], width=1.4, dash="dashed")
    few = np.array([0, 60, 120, 200, 300, 400, 500])
    dots(c, f, few, -rate * few / math.log(10), INKS[1])
    dots(c, f, few, -np.log10(1 + rate * few), INKS[2], hollow=True)
    c.text((9.85, f(0, -1.82)[1]), STRUT + "run 1", pos="right", color=INKS[1])
    c.text((9.85, f(0, -0.72)[1]), STRUT + "run 2", pos="right", color=INKS[2])
    model(c, 13.3, 0.25)
