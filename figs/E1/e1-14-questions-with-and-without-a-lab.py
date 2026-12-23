"""E1, Chapter 14, fig:day-with-and-without. Eight questions, what stands in the way, and where the number comes from."""

from _e1 import page
from _e1_14 import GOOD, STRUT

from chb.figlib import FULL, figure
from chb.figlib.table import Table

ROWS = (("How much vitamin C is in this juice?", "none", "lab, with an adult"), ("How much water does our tap lose?", "none", "lab: cup and clock"),
        ("How far do two oranges differ?", "none", "lab, with an adult"), ("How much caffeine did I have today?", "a body", "paper: labels, a sum"),
        ("How hard is our water?", "none", "paper: the water report"), ("How many mg are in this painkiller?", "a medicine", "paper: the box"),
        ("Which drain cleaner is stronger?", "a cleaner", "paper: two labels"), ("What is in the old jar?", "no label", "ask the waste office"))


@figure("e1-14-questions-with-and-without-a-lab", size=(FULL, 2.45), kind="graph",
        alt="A table of eight questions. Three have a lab at home: the vitamin C in a juice, the water that a tap loses, and how far two oranges differ. Five "
            "get their number from paper or from a person: caffeine, the hardness of water, a painkiller, a drain cleaner, and an old jar with no label.")
def questions(c):
    page(c, FULL, 2.45)
    t = Table(c, [[STRUT + w for w in r] for r in ROWS], head=[STRUT + "question", STRUT + "stop sign", STRUT + "where the number comes from"],
              widths=[6.2, 2.3, 4.3], height=0.66, at=(0.3, 6.1), align="left")
    t.tint(row=(0, 2), color=GOOD)
