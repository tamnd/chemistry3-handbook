"""S13, Chapter 11, fig:fam-opposite-ways. Two families that go opposite ways in the table."""

from _s13_11 import SALT, SOFT

from chb.figlib import FULL, figure, ptable


@figure("s13-11-opposite-ways", size=(FULL, 3.0), kind="periodic-table",
        alt="The periodic table with group 1 without hydrogen in green and group 17 in orange. An arrow beside group 1 points down, with the words: loses its electron more easily. An arrow beside "
            "group 17 points up, with the words: takes an electron from the ones below.")
def ways(c):
    green, orange = "#A7DCD5", "#F3CFA6"
    ptable.ptable(c, colours={**{s: green for s in ("Li", "Na", "K", "Rb", "Cs", "Fr")}, **{s: orange for s in ("F", "Cl", "Br", "I", "At")}})
    c.arrow((1.4, -1.65), (1.4, -7.4), color=SOFT, width=1.8)
    c.arrow((16.62, -6.4), (16.62, -1.65), color=SALT, width=1.8)
    c.text((2.5, -0.85), "down: loses one more easily", pos="right", gap=0, color=SOFT)
    c.text((7.3, -2.2), "up: takes one from those below", pos="center", color=SALT)
