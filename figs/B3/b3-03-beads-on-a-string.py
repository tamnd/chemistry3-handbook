"""B3, Chapter 3, fig:pkg-string. 1000 pairs to scale: bare, 332 nm, and with five beads, 5 x 29 nm."""

from _b3 import DNA, page
from _b3_01 import words
from _b3_03 import bead
from chb.figlib import FULL, figure

K = 12.6 / 332                                   # cm for a nanometre
STEP = 29            # a bead with its free thread


@figure("b3-03-beads-on-a-string", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Above a straight thread 332 nanometres long. Below the same thread with five beads, each 11 nanometres wide, with 18 nanometres of free thread between them. It is 145 nanometres long.")
def string(c):
    page(c, FULL, 1.75)
    x, width = 0.4, 2 * K * 28.35 * 0.9          # the thread is 2 nm thick
    c.segment((x, 3.45), (x + 332 * K, 3.45), color=DNA, width=width)
    words(c, x, 3.85, "1000 pairs, bare: 332 nm", "right")
    c.segment((x, 1.75), (x + 5 * STEP * K, 1.75), color=DNA, width=width)
    for k in range(5):
        bead(c, x + (STEP * (k + 0.5)) * K, 1.75, 5.5 * K, turn=0, width=width * 0.8)
    words(c, x, 2.3, f"the same 1000 pairs on five beads: {5 * STEP:.0f} nm", "right")
    c.segment((x, 0.75), (x + 50 * K, 0.75), color="ink", width=1.4)
    words(c, x + 50 * K + 0.12, 0.75, "50 nm", "right")
    words(c, 13.2, 0.75, "drawn to scale, computed", "left", "mutedtext")
