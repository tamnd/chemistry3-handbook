"""B3, Chapter 9, fig:rbs-error. The wrong idea, a ribosome with eyes, and what the ribosome tests and does not test."""

from _b3 import EDGE, RIGHT, WRONG, cross, hook, page
from _b3_01 import lines, words
from _b3_08 import bead
from _b3_09 import ONE, TWO, ribosome, trna
from chb.figlib import FULL, figure


@figure("b3-09-machine-that-thinks", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Left, crossed out: a ribosome with two eyes and the thought, I need an alanine now. Right: a ribosome with a transfer RNA in place A that carries glycine. An arrow to its foot says tested, three pairs. An arrow to its loaded end says not tested, any amino acid is taken.")
def thinks(c):
    page(c, FULL, 2.75)
    ribosome(c, 2.4, 1.7, 0.72)
    for d in (-0.55, 0.55):
        c.circle((2.4 + d, 3.6), 0.32, fill="white", color=EDGE, width=1.3)
        c.circle((2.4 + d + 0.1, 3.68), 0.12, fill=EDGE, color=None)
    c.path([(2.0, 2.85), (2.4, 2.72), (2.8, 2.85)], color=EDGE, width=1.4, smooth=True)
    c.rounded_rect(1.5, 5.5, 5.3, 6.55, 0.3, fill="white", color=EDGE, width=1.1)
    words(c, 3.4, 6.02, "Now I need an alanine.")
    for a, b, r in ((3.35, 5.25, 0.11), (3.15, 4.98, 0.07)):
        c.circle((a, b), r, fill="white", color=EDGE, width=1.0)
    cross(c, 5.35, 4.2, 0.3)
    c.segment((6.02, 0.4), (6.02, 6.6), color="#D5D9DE", width=0.8)
    x, y = 8.75, 1.8
    ribosome(c, x, y, 0.85)
    c.segment((x - 2.0, y + 0.12), (x + 2.0, y + 0.12), color="#86198F", width=3.0)
    trna(c, x, y, "P", None, 0.85, ONE)
    end = trna(c, x, y, "A", None, 0.85, TWO, tip=(0.1, 2.75))
    bead(c, end[0], end[1] + 0.3, "G", r=0.3)
    c.arrow((11.35, 2.3), (10.5, 2.3), color=RIGHT, width=1.5)
    lines(c, 11.45, 2.5, ("tested:", "three pairs"), "right", RIGHT)
    c.arrow((11.35, end[1] + 0.3), (end[0] + 0.42, end[1] + 0.3), color=WRONG, width=1.5)
    lines(c, 11.45, end[1] + 0.92, ("not tested:", "which amino", "acid it is"), "right", WRONG)
    hook(c, 6.5, 6.1, 0.24)
