"""E1, Chapter 14, the figure of exr:day-bad-run. The table of an afternoon, with a note on each run."""

from _e1 import page
from _e1_14 import STRUT

from chb.figlib import WIDE, figure
from chb.figlib.table import Table

ROWS = (("blank", "1", ""), ("standard", "30", ""), ("standard", "29", ""), ("standard", "31", ""), ("juice A", "34", ""), ("juice A", "35", ""), ("juice A", "24", "syringe slanted, a stream"),
        ("juice B", "26", ""), ("juice B", "25", ""), ("juice B", "27", "spilled a little water"))


@figure("e1-14-problem-drops-table", size=(WIDE, 2.65), kind="graph",
        alt="A table of ten cups with their drops. Blank 1. Standard 30, 29 and 31. Juice A 34, 35 and 24, with the note: syringe slanted, a stream. Juice B 26, 25 and 27, the last with the note: spilled "
            "a little water.")
def drops(c):
    page(c, WIDE, 2.65)
    Table(c, [[STRUT + w for w in r] for r in ROWS], head=[STRUT + "cup", STRUT + "drops", STRUT + "note, written at once"], widths=[2.6, 1.8, 5.4], height=0.58, at=(0.5, 6.55), align="left")
