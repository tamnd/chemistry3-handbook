"""Q2, Chapter 6, fig:ens-lab-measured. The empty graph of the data lab: six gases and the line of no misfit."""

from _q2_06 import FULL, GREY, SMALL, figure, graph, page, words
from _q2_06_gases import GASES, SIX

H = 2.9
NAMES = ("water", "methane", "nitrogen", "CO", r"CO$_2$", "ethane")
BOOK = [GASES[s][4] for s in SIX]
assert [f"{b + 1e-6:.2f}" for b in BOOK] == ["188.84", "186.37", "191.61", "197.66", "213.79", "229.16"]


@figure("q2-06-lab-measured-entropies", size=(FULL, H), kind="graph",
        alt="An empty graph for the reader. Six gases stand along the bottom with the entropy of the table in joules per kelvin and mole: water 188.84, methane 186.37, nitrogen 191.61, carbon monoxide 197.66, carbon dioxide 213.79 "
            "and ethane 229.16. The upright axis is your sum minus this value, from minus 1.5 to plus 1, with a line at zero.")
def f(c):
    page(c, H)
    g = graph(c, (1.5, 1.9, 12.9, 6.4), (0, 6), (-1.5, 1), [0.5, 1.5, 2.5, 3.5, 4.5, 5.5], [-1.5, -1, -0.5, 0, 0.5, 1], "", "your value minus the table, in J/(mol K)", xticklabels=[""] * 6)
    c.segment(g(0, 0), g(6, 0), width=1.4)
    for i, (s, b) in enumerate(zip(NAMES, BOOK, strict=True)):
        words(c, g(i + 0.5, 0)[0], 1.5, s)
        words(c, g(i + 0.5, 0)[0], 1.0, f"{b + 1e-6:.2f}", size=SMALL, color=GREY)
    words(c, 6.73, 0.4, "the entropy of the table under each name, in J/(mol K) at 298.15 K and 1 bar", size=SMALL, color=GREY)
