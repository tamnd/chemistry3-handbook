"""B3, Chapter 6, fig:trx-check-hairpin. Three ends of a message, all drawn upright. In b the row of U is missing, in c four letters of the second arm are changed. Check question; invented letters."""

from _b3 import page
from _b3_01 import words
from _b3_06 import ENDS, hairpin
from chb.figlib import FULL, figure


@figure("b3-06-check-remove-the-hairpin", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Three ends of a message, a, b and c, each drawn with two upright arms, a loop and a tail. a: left arm G C G G C C from below, right arm G G C C G C from above, tail seven U. b: the same arms, tail A C G A C U G. c: left arm as in a, right arm G C G G C C from above, tail seven U.")
def check_hairpin(c):
    page(c, FULL, 2.2)
    for k, name in enumerate("abc"):
        x = 2.0 + 4.5 * k
        a, loop, b, tail = ENDS[name]
        hairpin(c, x, 0.7, a, loop, b, tail, 0.36, bars=False, start=0.4)
        words(c, x + 0.6, 4.6, name)
