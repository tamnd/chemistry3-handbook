"""B3, Chapter 3, fig:pkg-how-full. The share of the nucleus taken by the bare thread and by the beads, against the width of the nucleus."""

import math

from _b3 import DNA, PROTEIN, page
from _b3_01 import plot, words
from chb.figlib import FULL, figure

THREAD = math.pi * 1e-6 * 6.2e9 * 0.332e-3                      # cubic micrometres
BEADS = 6.2e9 / 200 * math.pi * 5.5 ** 2 * 5.5 * 1e-9


@figure("b3-03-how-full-is-a-nucleus", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two falling curves against the width of the nucleus from 5 to 15 micrometres. The beads take 25 percent at 5 micrometres, 3.1 percent at 10 and 0.9 percent at 15. The bare thread takes 10, 1.2 and 0.4 percent.")
def how_full(c):
    page(c, FULL, 2.7)
    at = plot(c, 1.3, 1.05, 11.6, 4.95, (5, 15), (0, 25), [5, 7.5, 10, 12.5, 15], [0, 5, 10, 15, 20, 25], "width of the nucleus, micrometres", "share of the nucleus, percent")
    for size, ink, name, spot in ((BEADS, PROTEIN, "beads", (3.55, 4.1)), (THREAD, DNA, "bare thread", (1.55, 1.65))):
        def share(d, size=size):
            return 100 * size / (math.pi * d ** 3 / 6)
        c.path([at(d / 20, min(25, share(d / 20))) for d in range(100, 301)], color=ink, width=2.0)
        for d in (5, 7.5, 10, 15):
            x, y = at(d, min(25, share(d)))
            if name == "beads" or d < 10:
                words(c, x + 0.35 * (d == 5), y + (-0.1 if d == 5 else 0.3), f"{share(d):.2g}", "right" if d == 5 else "center", ink)
        words(c, *spot, name, "right", ink)
