"""P7, Chapter 7, fig:btv-rate-or-ladder. What each of the two tables can say."""

from _p7 import page
from _p7_07 import grid

from chb.figlib import FULL, figure

ROWS = [["question", "table of potentials", "exchange current"], ["Which way can it go?", "yes", "no"], ["How much work at best?", "yes", "no"],
        ["How fast does it go?", "no", "yes"], ["Does the metal matter?", "no", "yes"]]


@figure("p7-07-rate-or-ladder", size=(FULL, 1.75), kind="drawing",
        alt="A table with four questions. The table of potentials answers which way a reaction can go and how much work it gives at best. The exchange current "
            "answers how fast it goes and shows that the metal matters. Neither answers the questions of the other.")
def ladder(c):
    page(c, FULL, 1.75)
    grid(c, 0.7, 4.05, (4.6, 3.8, 3.6), ROWS)
