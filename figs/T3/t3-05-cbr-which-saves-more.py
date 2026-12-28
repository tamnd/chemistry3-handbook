"""T3, Chapter 5, fig:cbr-saves-more. The map of selectivity and loading, with the line on which both heaps weigh the same."""

from _t3 import GONE, ROUND, WATER, page, says, tint, words
from _t3_05 import Paper, beside, border, dot

from chb.figlib import figure


@figure("t3-05-cbr-which-saves-more", size=(5.3, 3.4), kind="graph", aspect="auto",
     alt="A map with the selectivity from 0.80 to 1.00 to the right and the loading by mass from 0 to 1.5 percent up. A falling line parts it: 1.5 percent at 0.80, 0.67 at 0.90, 0.12 at 0.98. Above the line the catalyst is the larger heap, below it the mistakes. The team stands at 0.90 and 0.5 percent, just below the line.")
def map_(c):
    page(c, 5.3, 3.4)
    p = Paper(c, (1.6, 12.6), (1.5, 7.4), (0.80, 1.00), (0, 1.5))
    line = [p.at(s / 1000, border(s / 1000)) for s in range(800, 1001, 4)]
    c.polygon(line + [p.at(0.80, 0)], fill=tint(WATER, 0.85), color=None)
    c.polygon(line + [p.at(1.0, 1.5)], fill=tint(GONE, 0.85), color=None)
    p.left((0, 0.5, 1.0, 1.5), "loading by mass, in percent", ["0", "0.5", "1.0", "1.5"], grid=True)
    p.bottom((0.80, 0.85, 0.90, 0.95, 1.00), "selectivity", ["0.80", "0.85", "0.90", "0.95", "1.00"], grid=True)
    c.path(line, color=ROUND, width=2.0)
    words(c, 9.8, 5.9, ["the catalyst is the larger heap:", "halve the loading"], colour=GONE)
    words(c, 4.2, 2.35, ["the mistakes are the larger heap:", "halve the mistakes"], colour=WATER)
    q = p.at(0.90, 0.5)
    dot(c, q, "dot", "ink", 0.12)
    beside(c, q, "the team", "left", 0.22)
    says(c, 13.2, 8.1, "computed from our past and solvent")
