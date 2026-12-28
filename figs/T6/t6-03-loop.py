"""T6, Chapter 3, fig:sel-loop. A tube with a loop of one litre back for each litre that leaves, with the shares of A."""

import math

from _t6 import A, MARK, TUBE, page, says, words
from _t6_03 import loopdoor, loopleft
from _vessels import tube

from chb.figlib import FULL, figure


@figure("t6-03-loop", size=(FULL, 2.35), kind="drawing",
        alt="Fresh feed with a share of A of 1.00 meets a pipe that comes back. The mixture enters a tube with 0.61 and leaves it "
            "with 0.23. Behind the tube the stream is split: one litre leaves, and one litre goes back to the inlet through a pipe "
            "under the tube.")
def views(c):
    page(c, FULL, 2.35)
    s, d = loopleft(1, 2), loopdoor(1, 2)
    y = 4.3
    tube(c, 4.2, y, length=5.0, h=1.0, left=lambda u: d * math.exp(-u), arrows=False)
    c.arrow((0.5, y), (2.35, y), width=1.6)
    c.circle((2.6, y), 0.2, fill="#ffffff", color="ink", width=1.4, layer=MARK)
    c.arrow((2.85, y), (4.1, y), width=2.4)
    c.arrow((9.25, y), (10.35, y), width=2.4)
    c.circle((10.6, y), 0.2, fill="#ffffff", color="ink", width=1.4, layer=MARK)
    c.arrow((10.85, y), (12.9, y), width=1.6)
    c.path([(10.6, y - 0.25), (10.6, 2.0), (2.6, 2.0), (2.6, y - 0.27)], color="ink", width=1.6, arrow="->")
    words(c, 1.3, y + 0.42, "1 litre")
    words(c, 1.3, y - 0.42, "A: 1.00", colour=A)
    words(c, 3.45, y + 0.42, "2 litres")
    words(c, 3.45, y - 0.42, f"A: {d:.2f}", colour=A)
    words(c, 6.7, y + 0.85, "two chances, counted with the fresh feed", colour=TUBE)
    words(c, 9.8, y + 0.42, "2 litres")
    words(c, 11.95, y + 0.42, "1 litre")
    words(c, 11.95, y - 0.42, f"A: {s:.2f}", colour=A)
    words(c, 6.6, 2.38, "1 litre goes back")
    words(c, 6.6, 1.62, f"A: {s:.2f}", colour=A)
    words(c, 2.6, y + 0.95, "mix", colour="mutedtext")
    words(c, 10.6, y + 0.95, "split", colour="mutedtext")
    says(c, 13.2, 0.4, "computed, first order, not to scale")
