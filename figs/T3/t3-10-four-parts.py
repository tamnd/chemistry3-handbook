"""T3, Chapter 10, fig:lca-four-parts. The four parts of an account, with arrows that go back."""

from _t3 import GREY, ROUND, box, page, words

from chb.figlib import figure


@figure("t3-10-four-parts", size=(5.3, 3.1), kind="drawing",
        alt="Three boxes one under the other: goal and line, table of flows, impact. To the right one tall box, reading and doubting, with double arrows to each of the three.")
def fig(c):
    page(c, 5.3, 3.1)
    rows = (("1. goal and line", "What for? For whom? What unit?"), ("2. table of flows", "What crosses the line, and how much?"), ("3. impact", "What does it do to climate, water, land?"))
    for k, (a, b) in enumerate(rows):
        y = 6.7 - 2.35 * k
        box(c, 4.2, y, 7.6, 1.5, [a, b], strong=k == 0)
        if k:
            c.arrow((4.2, y + 1.55), (4.2, y + 0.8), width=1.1)
        c.arrow((8.1, y + 0.2), (9.75, y + 0.2), width=1.0)
        c.arrow((9.75, y - 0.25), (8.1, y - 0.25), color=ROUND, width=1.0)
    box(c, 11.5, 4.35, 3.4, 6.2, ["4. reading", "", "Which number", "decides?", "What is weak?", "", "Go back", "and mend it."])
