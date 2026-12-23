"""S14, Chapter 12, fig:des-lab-table-of-answers. The empty table of the lab."""

from _s14_12 import page, table

from chb.figlib import FULL, figure

ROWS = ("grains, powder or crystals?", "in water: clear, cloudy or grains?", "in oil: gone or still there?", "the dry solid: lamp?", "the water: lamp?", "my guess", "the list says")


@figure("s14-12-lab-table-of-answers", size=(FULL, 2.3), kind="drawing",
        alt="An empty table with five numbered columns and seven rows: grains, powder or crystals; in water; in oil; the lamp with the dry solid; the lamp with the water; my guess; what the "
            "list says.")
def answers(c):
    page(c, FULL, 2.3)
    table(c, 0.1, 5.7, [5.36] + [1.58] * 5, [[w] + [None] * 5 for w in ROWS], ["", "1", "2", "3", "4", "5"], 0.7, 0.55)
