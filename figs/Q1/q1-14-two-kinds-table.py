"""Q1, Chapter 14, fig:mis-two-kinds-table. Electrons that dodge and electrons that must decide, side by side."""

from _q1_14 import FULL, page, rows_of

from chb.figlib import figure

H = 2.85


@figure("q1-14-two-kinds-table", size=(FULL, H), kind="drawing",
        alt="A table of two columns, electrons dodge and electrons must decide, with five rows: the other name, where it is found, what the curve does, the largest weight, and what repairs it.")
def kinds(c):
    page(c, FULL, H)
    rows_of(c, 0.25, 7.0, (2.55, 5.2, 5.2), [
        ("other name", "dynamic", "static"),
        ("where", ["in every atom and molecule,", "at every distance"], ["pulled bonds, close levels,", "many atoms of metals"]),
        ("the curve", ["a gap to the truth that", "hardly changes"], ["a gap that grows when", "you pull"]),
        ("the function", ["one weight near 1, and", "very many tiny ones"], "two or more large weights"),
        ("the cure", ["many small additions", "to one determinant"], ["begin with more than one", "determinant"])],
        head=("", "electrons dodge", "electrons must decide"))
