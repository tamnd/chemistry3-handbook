"""E1, Chapter 9, fig:scl-poster. The poster for the door of the cupboard: the rule large, the examples small."""

from _e1 import page
from _e1_09 import BAD
from _e1_ideas import STRUT

from chb.figlib import FILL, FULL, figure, tint
from chb.figlib.table import Table

ROWS = [["bleach + toilet cleaner, descaler or vinegar", "an acid: chlorine, a poisonous gas"],
        ["bleach + ammonia", "chloramines, poisonous gases"],
        ["bleach + any other cleaner, also dish soap", "the label may hide an acid or ammonia"],
        ["drain cleaner + anything, also a second one", "it can get hot at once, or give a gas"]]


@figure("e1-09-never-in-the-same-bucket", size=(FULL, 3.5), kind="drawing",
        alt="A poster. In large letters: one product at a time. Below: from its own bottle, and rinsed away before the next one. If the label does not "
            "say that two products may meet, they do not meet. Then a small table with four examples and the line: this list is not "
            "complete. Last a line for the number of the poison centre.")
def poster(c):
    page(c, FULL, 3.5)
    c.rounded_rect(0.05, 0.05, 13.4, 8.8, 0.2, color=BAD, width=2.2)
    c.rounded_rect(0.2, 5.75, 13.25, 8.65, 0.12, color=None, fill=tint(BAD, 0.88), layer=FILL)
    c.text((6.72, 8.05), r"\Large\textbf{One product at a time}", pos="center")
    c.text((6.72, 7.3), STRUT + "from its own bottle, and rinsed away before the next one", pos="center")
    c.text((6.72, 6.6), STRUT + "If the label does not say that two products may meet,", pos="center")
    c.text((6.72, 6.15), STRUT + "they do not meet.", pos="center")
    Table(c, ROWS, head=["for example, never", "because"], widths=(6.7, 6.1), height=0.6, at=(0.32, 5.45), align="left", pad=0.12)
    c.text((6.72, 1.75), STRUT + r"\textbf{This list is not complete.} The rule above holds for all the others.", pos="center")
    c.text((0.5, 0.8), STRUT + "Poison centre or emergency number:", pos="right", gap=0)
    c.segment((6.7, 0.65), (12.9, 0.65), color="ink", width=0.8)
