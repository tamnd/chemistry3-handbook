"""B3, Chapter 6, fig:trx-helpers. A start in a large cell as a sketch: helpers beside the start, and one on a far place that comes near by a loop of the DNA."""

from _b3 import page, tint
from _b3_01 import lines, words
from _b3_06 import FACTOR, MACHINE, SIGMA, curve, double, polymerase
from chb.figlib import FULL, figure


def helper(c, x, y, r=0.42):
    c.circle((x, y), r, fill=tint(FACTOR, 0.55), color=FACTOR, width=1.2)


@figure("b3-06-helpers-on-the-line", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A thread of DNA comes in from the left, makes a large loop and comes back over itself. On the lower part sits the machine at the start of a gene, with two round helpers to its left. A third helper sits on an orange piece of the loop above and touches the machine from there.")
def helpers(c):
    page(c, FULL, 2.6)
    polymerase(c, 8.3, 1.45, 2.7, 1.7)
    double(c, [(13.3, 1.3), (10.5, 1.3), (8.0, 1.3), (5.0, 1.3), (3.0, 1.45), (1.6, 2.4), (1.5, 4.0), (2.8, 5.3), (4.8, 5.3), (6.2, 4.3), (7.4, 3.6), (8.8, 3.6), (10.2, 4.3), (11.6, 5.3), (13.2, 5.6)])
    curve(c, [(7.1, 3.72), (7.7, 3.56), (8.5, 3.56), (9.1, 3.72)], SIGMA, 5.2)
    helper(c, 8.1, 2.9)
    for x in (5.5, 6.5):
        helper(c, x, 1.65)
    c.arrow((9.9, 1.75), (11.6, 1.75), color="ink", width=1.2)
    words(c, 12.0, 0.75, "the gene")
    words(c, 8.3, 0.25, "machine", colour=MACHINE)
    words(c, 6.0, 0.7, "helpers", colour=FACTOR)
    lines(c, 9.6, 3.25, ("the far place,", "with its helper"), "right", SIGMA)
