"""T4, Chapter 3, a problem. The ratio of the gas when a part of the steam is replaced by carbon dioxide."""

from _t4_03 import FULL, MASS, curve, figure, page, plot, says

H = 2.7


@figure("t4-03-problem-mixed-feed", size=(FULL, H), kind="graph",
        alt="A graph of the moles of hydrogen for one mole of carbon monoxide against the share of carbon dioxide among the partners of methane, from 0 to 1. The curve falls from 3 at 0 through 2 at one third and 1.67 at one half to 1 at 1, first steeply and then more slowly.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.2, 11.6, 5.8), (0, 1), (0, 3), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 1, 2, 3), "carbon dioxide, share of the partners of methane", "H₂ : CO in the gas", grid=True)
    curve(c, at, lambda y: (3 - y) / (1 + y), 0, 1, MASS, width=2.0)
    says(c, 13.3, 6.35, "computed from two equations, all methane used")
