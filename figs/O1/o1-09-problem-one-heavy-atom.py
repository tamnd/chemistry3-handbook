"""O1, Chapter 9, fig:eli-problem-heavy. Two forms of 2-bromobutane with one heavy hydrogen atom, for a problem."""

import _o1_09
from _o1_09 import circle, page, words

from chb.figlib import WIDE, figure

_o1_09.LETTERS["D"], _o1_09.HUE["D"] = r"\mathrm{D}", "#B45309"


@figure("o1-09-problem-one-heavy-atom", size=(WIDE, 1.6), kind="structure",
        alt="Two Newman circles, P and Q, with Br at the top in front, CH3 at the lower right and H at the lower left. Behind, CH3 stands at the bottom. In P H is at the upper left and D at the upper right; in Q D is "
            "at the upper left and H at the upper right.")
def heavy(c):
    page(c, WIDE, 1.6)
    for x, name, back in ((2.9, "P", ("H", "D", "CH3")), (8.0, "Q", ("D", "H", "CH3"))):
        circle(c, (x, 1.95), ("Br", "CH3", "H"), back, 300, r=0.5, reach=1.08, gone=None)
        words(c, x - 1.6, 3.6, name)
