"""B3, Chapter 13, fig:sqc-rain. Simulated with a fixed seed: 25 and 75 reads of 40 letters on a text of 1000. The moving figure is interactive/rain-on-a-line."""

from _b3 import WRONG
from _b3_01 import words
from _b3_12 import SHORT_ONE, page
from _b3_13 import DROP, ROAD, dry, rain
from chb.figlib import FULL, figure


@figure("b3-13-rain-on-a-line", size=(FULL, 3.0), aspect="auto", kind="particles",
        alt="Two pictures of a long line with short blue bars above it. Above, 25 bars at chance places leave many red gaps in the line, together 356 of 1000 letters. Below, 75 bars lie up to twenty rows high, and still a few red gaps are left, together 61 letters.")
def rain_on_a_line(c):
    page(c, FULL, 3.0)
    x, w = 0.2, 10.0 / ROAD
    for y, n, step in ((5.25, 25, 0.2), (0.45, 75, 0.19)):
        reads = rain(n)
        gaps = dry(reads)
        for a, k in reads:
            c.segment((x + w * a, y + 0.3 + step * k), (x + w * (a + DROP), y + 0.3 + step * k), color=SHORT_ONE, width=2.6)
        c.segment((x, y), (x + w * ROAD, y), color="#9CA3AF", width=3.0)
        for a, b in gaps:
            c.segment((x + w * a, y), (x + w * b, y), color=WRONG, width=5.0)
        u = 10.6
        words(c, u, y + 1.35, f"{n} reads of {DROP} letters", "right")
        words(c, u, y + 0.85, f"coverage {n * DROP // ROAD}", "right")
        words(c, u, y + 0.35, f"{sum(b - a for a, b in gaps)} of {ROAD} unread", "right", WRONG)
