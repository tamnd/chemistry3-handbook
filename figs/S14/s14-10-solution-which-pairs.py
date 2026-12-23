"""S14, Chapter 10, fig:ice-solution-pairs. The five pairs of the problem with their hydrogen bonds."""

from _s14 import page
from _s14_10 import five_pairs

from chb.figlib import FULL, figure


@figure("s14-10-solution-which-pairs", size=(FULL, 3.3), kind="drawing",
        alt="The five pairs again. A has a dotted line from an H of water to the lone pair of N, C one from an H of water to a lone pair of O, E one from H to a lone pair of the other F. B and "
            "D have the words no line.")
def pairs(c):
    page(c, FULL, 3.3)
    five_pairs(c, lines=True)
