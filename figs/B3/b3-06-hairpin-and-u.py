"""B3, Chapter 6, fig:trx-hairpin. The end of a message: a hairpin of G and C behind the machine and a row of U on the read strand, and then the message is off. Invented letters."""

from _b3 import page
from _b3_01 import words
from _b3_06 import APART, ENDS, READ, RNA, hairpin, lane, polymerase
from _b3_strand import end, partner, strand
from chb.figlib import FULL, figure


@figure("b3-06-hairpin-and-u", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Left, a message whose end is still in the machine. A piece with six letters G and C stands upright and pairs with itself, with a loop of four letters on top. To the right of it seven letters U lie on seven letters A of the read strand. Right, the same message has come off, and the DNA below it is closed.")
def hairpin_and_u(c):
    page(c, FULL, 2.95)
    a, loop, b, tail = ENDS["a"]
    polymerase(c, 6.0, 2.05, 5.2, 2.7)
    xs = hairpin(c, 4.0, 2.75, a, loop, b, tail)
    y = 2.75 + 0.12 - APART + 0.36
    strand(c, xs[0], y, partner(tail), True, "right", 0.42, width=0.36, size="scriptsize")
    end(c, xs[-1] + 0.24, 2.75, "3", "right")
    c.arrow((9.0, 3.0), (9.75, 3.0), color="ink", width=1.4)
    words(c, 3.3, 7.2, "a hairpin of G and C", colour=RNA)
    words(c, 5.3, 3.6, "a row of U", "right", RNA)
    words(c, xs[3], 1.0, "read strand", colour=READ)
    hairpin(c, 12.0, 3.2, a, loop, b, tail[:4], 0.36, start=0.6)
    lane(c, 10.0, 13.3, 1.7)
    words(c, 11.65, 1.0, "DNA, closed", colour=READ)
