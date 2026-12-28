"""T4, Chapter 14, fig:rtk-check-which-layer. Check question: five measures without the name of their layer."""

from _t4_14 import FULL, figure, page, table

ROWS = (("", "A measure of an invented plant", "Which layer?"), ("1", "Once a month the siren of the town is tried out.", ""), ("2", "Only one lorry load is kept in the yard, and not ten.", ""), ("3", "A wall round the tank keeps in what leaks.", ""),
        ("4", "Two people read each gauge and sign the sheet.", ""), ("5", "A detector switches a light on at the gate.", ""))


@figure("t4-14-check-which-layer", size=(FULL, 2.2), kind="drawing",
        alt="A table with five measures and an empty column for the layer. The siren of the town is tried out once a month. Only one lorry load is kept in the yard. A wall round the tank keeps in what leaks. Two people read each gauge and sign the sheet. A detector switches a light on at the gate.")
def views(c):
    page(c, FULL, 2.2)
    table(c, 0.15, 5.3, (0.7, 9.0, 3.6), ROWS, h=0.8)
