"""B3, Chapter 3, fig:pkg-turn-the-bead. The bead of entry 1KX5: the phosphorus atoms of both strands and one point for each unit of the protein, from the side and half from above."""

from _b3 import page
from _b3_01 import panel, words
from _b3_03 import real_bead
from chb.figlib import FULL, figure


@figure("b3-03-turn-the-bead", size=(FULL, 2.85), aspect="auto", kind="molecule-3d",
        alt="Left: the bead from the side. A drum of protein with two turns of double-stranded DNA round it, one above the other. In front the DNA runs from the upper left to the lower right. Right: the same bead tilted, so that the DNA looks like a ring round the protein.")
def bead_turned(c):
    page(c, FULL, 2.85)
    for x0, x1, turn, tilt, title in ((0.1, 6.65, 90, 0, "from the side"), (6.8, 13.35, 90, 62, "tilted by 62 degrees")):
        panel(c, x0, 0.1, x1, 7.1)
        words(c, (x0 + x1) / 2, 6.72, title)
        real_bead(c, ((x0 + x1) / 2, 3.45), 0.47, turn, tilt)
    c.segment((0.4, 0.5), (0.4 + 2 * 0.47, 0.5), color="ink", width=1.6)
    words(c, 0.4 + 2 * 0.47 + 0.1, 0.5, "2 nm", "right")
