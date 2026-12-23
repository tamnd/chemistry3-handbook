"""S14, Chapter 12, fig:des-check-one-row. Three rows with empty places, for the check questions."""

from _s14_12 import page, table

from chb.figlib import FULL, figure


@figure("s14-12-check-one-row", size=(FULL, 1.55), kind="drawing",
        alt="A table with three substances and the four questions. Lithium fluoride, LiF, and paraffin wax have only empty places. Substance X has the answers no, yes, no and "
            "an empty place, and its structure is empty.")
def check(c):
    page(c, FULL, 1.55)
    heads = ["", "below 300 °C?", "dry current?", "in water?", "melt current?", "structure"]
    rows = [["lithium fluoride", None, None, None, None, None], ["paraffin wax", None, None, None, None, None], ["substance X", "no", "yes", "no", None, None]]
    table(c, 0.08, 3.8, [2.8, 2.25, 2.1, 1.8, 2.3, 2.05], rows, heads, 0.95, 0.65)
