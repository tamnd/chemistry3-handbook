"""M1, Chapter 2, fig:gnt-problem-osmosis. The pressure divided by the mass in a litre at four concentrations."""

from _m1_02 import FULL, Graph, dot, figure, osmosis_axes, page, says


@figure("m1-02-problem-osmosis-graph", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="A graph with a fine grid: the osmotic pressure divided by the mass in a litre, from 20 to 40, against the mass in a litre from 0 to 9 grams. Four points: 27.3 at 2, 29.7 at 4, 32.2 at 6 and 34.7 at 8.")
def problem(c):
    page(c, FULL, 2.85)
    g = osmosis_axes(c)
    says(c, 13.1, 6.7, "computed")
    assert isinstance(g, Graph) and FULL and dot
