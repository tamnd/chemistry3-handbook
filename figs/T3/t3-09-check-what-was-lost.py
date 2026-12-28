"""T3, Chapter 9, fig:dlt-check-what-was-lost. Four changes that make a molecule milder, each with a box to name the price it asks
of the molecule's own job. For the reader to fill in."""

from _t3 import GREY, page, words
from chb.figlib import figure


@figure("t3-09-check-what-was-lost", size=(5.3, 2.5), kind="drawing",
        alt="A small table. A left column lists four changes that make a molecule milder: tie it to a long chain; add a "
            "water-loving tag; remove the fitting part; make it break down after use. A right column is an empty box beside each, "
            "headed what might the job lose, for the reader to fill in. A drawing.")
def check(c):
    page(c, 5.3, 2.5)
    rows = ["tie it to a long chain (too large)",
            "add a water-loving tag (it leaves)",
            "remove the fitting part (no key)",
            "make it break down after use"]
    words(c, 2.9, 6.0, "the change", colour="ink", size="small")
    words(c, 10.3, 6.0, "what might the job lose?", colour="ink", size="small")
    for i, row in enumerate(rows):
        y = 5.1 - 1.15 * i
        words(c, 0.4, y, row, pos="right", size="small")
        c.rounded_rect(8.0, y - 0.42, 12.6, y + 0.42, 0.08, color=GREY, width=0.9)
