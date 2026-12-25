"""B2, Chapter 9: lab nitrogen table."""

from _b2_09 import NITROGEN, page, phosphate, table, words
from chb.figlib import FULL, figure


@figure("b2-09-lab-nitrogen-table", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A table with five columns, the packet, protein in 100 grams, nitrogen, urea and bonds. The first row is worked "
            "through, an invented packet with 13 grams of protein, 2.08 grams of nitrogen, 4.5 grams of urea and 0.30 moles of "
            "bonds. Three rows are empty.")
def lab_nitrogen_table(c):
    page(c, FULL, 1.95)
    rows = [["packet", "protein in 100 g", "nitrogen", "urea", "phosphate bonds"], ["invented", "13 g", "2.08 g", "4.5 g", "0.30 mol"], *[["", "", "", "", ""]] * 3]
    table(c, 0.33, 4.1, [2.6, 2.8, 2.3, 2.3, 2.8], rows, 0.72)
    x = 0.33 + 2.6
    for a, t in ((2.8, "divide by 6.25"), (2.3, "× 2.14"), (2.3, r"× 4 / 60")):
        x += a
        c.arrow((x - 0.55, 4.3), (x + 0.55, 4.3), color=NITROGEN, width=1.2)
        words(c, x, 4.65, t, NITROGEN)
