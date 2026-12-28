"""T4, Chapter 14, fig:rtk-check-read-the-record. Check question: three lines of an invented record."""

from _t4_14 import FULL, figure, page, says, table

ROWS = (("plant", "substance", "to the air", "to the water", "on site in all", "how known"), ("1", "methanol", "42 t", "1.2 t", "43.2 t", "estimated"), ("2", "ammonia", "6 t", "0 t", "6 t", "measured"),
        ("3", "lead", "0.02 t", "0.01 t", "118 t", "estimated"))


@figure("t4-14-check-read-the-record", size=(FULL, 1.5), kind="drawing",
        alt="A table with three invented plants. Plant 1 reports methanol, 42 tonnes to the air, 1.2 to the water, 43.2 on site in all, estimated. Plant 2 reports ammonia, 6 tonnes to the air, none to the water, 6 in all, measured. Plant 3 reports lead, 0.02 tonnes to the air, 0.01 to the water, 118 on site in all, estimated.")
def views(c):
    page(c, FULL, 1.5)
    table(c, 0.2, 3.6, (1.4, 2.3, 2.2, 2.4, 2.5, 2.4), ROWS, h=0.75)
    says(c, 13.4, 0.25, "invented")
