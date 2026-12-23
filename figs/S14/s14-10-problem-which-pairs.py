"""S14, Chapter 10, fig:ice-problem-pairs. Five pairs of molecules for a problem."""

from _s14 import page
from _s14_10 import five_pairs

from chb.figlib import FULL, figure


@figure("s14-10-problem-which-pairs", size=(FULL, 3.3), kind="drawing",
        alt="Lewis pictures of five pairs of molecules. A: water and ammonia. B: two molecules of dimethyl ether. C: water and dimethyl ether. D: water and methane. E: two molecules of "
            "hydrogen fluoride.")
def pairs(c):
    page(c, FULL, 3.3)
    five_pairs(c)
