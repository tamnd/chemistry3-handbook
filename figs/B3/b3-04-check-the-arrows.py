"""B3, Chapter 4, fig:rpl-check-arrows. The step again with three arrows: a at the base goes the wrong way, b and c are right."""

from _b3 import page
from _b3_04 import adding
from chb.figlib import FULL, figure


@figure("b3-04-check-the-arrows", size=(FULL, 2.25), aspect="auto", kind="mechanism",
        alt="The step that adds a letter with three curved arrows. Arrow a goes from the hydrogen ion to a base below. Arrow b goes from the free pair of the oxygen at the end of the strand to phosphorus. Arrow c goes from the bond between phosphorus and oxygen to the oxygen that leaves.")
def check_arrows(c):
    page(c, FULL, 2.25)
    adding(c, 3.0, 3.15, ions=False, wrong=True, names=("a", "b", "c"))
