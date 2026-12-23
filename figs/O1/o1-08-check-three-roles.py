"""O1, Chapter 8, fig:sub-check-roles. Four exchanges for the check questions, with their arrows and without words."""

from _o1_08 import page, state, step, words

from chb.figlib import FULL, figure

FOUR = [("A", "methanethiolate-and-bromoethane", 0.75, 4.5), ("B", "cyanide-and-1-bromopropane", 7.6, 4.5),
        ("C", "hydroxide-and-trimethylsulfonium", 0.75, 1.45), ("D", "ammonia-and-iodomethane", 7.6, 1.45)]


@figure("o1-08-check-three-roles", size=(FULL, 2.4), kind="drawing",
        alt="Four exchanges with their arrows. A: the methanethiolate ion and bromoethane. B: the cyanide ion and 1-bromopropane. C: the hydroxide "
            "ion and the trimethylsulfonium ion. D: ammonia and iodomethane.")
def four(c):
    page(c, FULL, 2.4)
    for letter, name, x, y in FOUR:
        state(c, step(name), 1, x + 0.3, y, letters="all")
        words(c, x - 0.35, y + 0.95, letter, "accent")
    c.segment((6.75, 0.2), (6.75, 5.9), color="light", width=0.8)
    c.segment((0.2, 3.05), (13.2, 3.05), color="light", width=0.8)
