"""F2, Chapter 8, fig:dis-ether-date. The label of a bottle with a solvent that forms peroxides."""

from _f2_08 import PUSH, note
from _f2_label import bottle, left

from chb.figlib import WIDE, figure


@figure("f2-08-ether-and-its-date", size=(WIDE, 2.7), kind="apparatus",
        alt="A brown bottle with a white label. On the label: diethyl ether, forms peroxides, received 4 March 2026, opened 11 May 2026, tested, with two empty lines. Beside it three notes: "
            "the year of a closed bottle counts from this day; the six months of an open one count from here; the result and the name of the tester.")
def label(c):
    c.view(0, 14.4, 0, 9.2)
    bottle(c, 3.1, 0.2, 5.6, 7.8, colour="#8A5A2B", k=0.55)
    c.rounded_rect(0.6, 0.7, 5.6, 5.6, 0.1, fill="#FBF6E6", width=0.8)
    c.text((3.1, 5.05), "diethyl ether", gap=0)
    c.text((3.1, 4.35), "forms peroxides", gap=0, size="footnotesize", color=PUSH)
    for y, a, b in ((3.45, "received", "4 March 2026"), (2.6, "opened", "11 May 2026"), (1.75, "tested", "")):
        left(c, 0.8, y, a, size="footnotesize")
        if b:
            left(c, 2.75, y, b, size="footnotesize")
        c.segment((2.7, y - 0.3), (5.4, y - 0.3), color="muted", width=0.5)
    c.segment((2.7, 1.0), (5.4, 1.0), color="muted", width=0.5)
    note(c, (6.6, 4.6), "the year counts from here", (5.3, 3.5))
    note(c, (6.6, 2.9), "the six months count from here", (5.3, 2.65))
    note(c, (6.6, 1.2), "result, day and name", (5.3, 1.5))
