"""E1, Chapter 11, fig:led-old-cell-new-cell. Three batteries as a table, after the background paper of the Nobel Prize of 2019."""

from chb.figlib import FULL, figure, table

ROWS = [["zinc cell", "zinc goes into the liquid", "nothing: it is not made for it"],
        ["lead battery of a car", "both sides turn into lead sulfate", "both sides are built again"],
        ["lithium-ion cell", "ions move to the other side", "the ions move back"]]


@figure("e1-11-old-cell-new-cell", size=(FULL, 1.25), kind="graph",
        alt="A table of three batteries. Zinc cell: in use the zinc goes into the liquid, and it cannot be charged. Lead battery of a car: both sides turn into "
            "lead sulfate, and charging builds them again. Lithium-ion cell: ions move to the other side, and charging moves them back.")
def old_and_new(c):
    t = table.Table(c, ROWS, head=["battery", "in use", "on the charger"], widths=(3.5, 5.1, 4.8), height=0.66, align="left")
    t.frame(row=2)
