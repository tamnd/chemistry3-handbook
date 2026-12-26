"""B3, Chapter 4, fig:rpl-problem-fork. A poster of a fork that moves to the right. The older piece on the lower lane has its head towards the fork: it would grow at its 5' end."""

from _b3 import page
from _b3_01 import words
from _b3_04 import fork
from chb.figlib import FULL, figure


@figure("b3-04-problem-wrong-fork", size=(FULL, 1.75), aspect="auto", kind="mechanism",
        alt="A fork that opens towards the right. On the upper lane one new strand has its head at the right. On the lower lane the piece near the fork has its head at the left, and the other piece has its head at the right.")
def wrong_fork(c):
    page(c, FULL, 1.75)
    y = 2.2
    fork(c, 0.9, 12.8, y, 1.3, 1.3, 9.6, 0.6, 0.55, pieces=((8.4, 5.2), (1.2, 4.6)), slope=1.3)
    c.arrow((10.5, y + 0.8), (12.0, y + 0.8), color="ink", width=1.6)
    words(c, 11.25, y + 1.15, "the fork moves")
