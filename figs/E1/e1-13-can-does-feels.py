"""E1, Chapter 13, fig:cla-can-does-feels. Three columns with four examples."""

from _e1 import page
from _e1_13 import CAN, DOES, FEELS
from _e1_label import STRUT

from chb.figlib import FULL, figure, table

ROWS = (("caffeine", "keeps people awake", "tea: a little of it", "a break for you"),
        ("acetic acid", "destroys skin, undiluted", "vinegar: sour salad", "like home cooking"),
        ("citric acid", "takes limescale away", "descaler: a clean kettle", "shines like new"),
        ("a scent", "gives some an allergy", "soap: smells for an hour", "fresh as the sea"))


@figure("e1-13-can-does-feels", size=(FULL, 1.5), kind="graph",
        alt="A table with four rows and three coloured columns: what the substance can do, what this product does, what the pack would like you "
            "to feel. Caffeine, acetic acid, citric acid and a scent are the rows.")
def columns(c):
    page(c, FULL, 1.5)
    t = table.Table(c, [[STRUT + x for x in r[1:]] for r in ROWS], head=[STRUT + x for x in ("the substance can", "this product does", "you should feel")], left=[STRUT + r[0] for r in ROWS],
                    widths=(3.8, 3.8, 3.4), height=0.6, at=(2.2, 3.6), align="left", pad=0.14)
    for k, colour in enumerate((CAN, DOES, FEELS)):
        t.tint(col=k, color=colour)
