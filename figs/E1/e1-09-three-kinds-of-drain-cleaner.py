"""E1, Chapter 9, fig:scl-kinds. Three kinds of drain cleaner, by what the label names."""

from _e1 import page
from _e1_09 import BAD

from chb.figlib import FULL, figure
from chb.figlib.table import Table

ROWS = [["strong base", "sodium hydroxide,", "turns fat to soap,", "burns skin,"],
        ["", "potassium hydroxide", "breaks up hair", "eyes and throat"],
        ["strong acid", "sulfuric acid,", "breaks up what", "burns skin,"],
        ["", "hydrochloric acid", "sits there", "eyes and throat"],
        ["enzymes", "enzymes, bacteria", "slowly eats fat", "the mildest: read"],
        ["", "", "and hair", "the label all the same"]]


@figure("e1-09-three-kinds-of-drain-cleaner", size=(FULL, 1.75), kind="graph",
        alt="A table of three kinds of drain cleaner. A strong base with sodium or potassium hydroxide turns fat to soap and breaks up hair, and "
            "it burns skin, eyes and throat. A strong acid with sulfuric or hydrochloric acid breaks up what sits there, and it burns in the "
            "same way. Enzymes and bacteria eat fat and hair slowly and are the mildest.")
def kinds(c):
    page(c, FULL, 1.75)
    t = Table(c, ROWS, head=["kind", "words on the label", "what it does in the pipe", "what it does to you"], widths=(2.4, 3.8, 3.7, 3.4), height=0.58, at=(0.03, 4.3), align="left", pad=0.12)
    t.tint(row=(0, 3), color=BAD, k=0.88)
    for y in (1, 3):
        c.segment((0.03, t.y(y) - 0.29), (13.33, t.y(y) - 0.29), color="muted", width=0.6)
