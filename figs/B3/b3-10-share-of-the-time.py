"""B3, Chapter 10, fig:swi-share-of-the-time. One place in 100 minutes, simulated: a repressor stays 5 minutes on average, and a free spell lasts 5/(1.66 n) minutes on average with n copies."""

from _b3 import page
from _b3_01 import words
from _b3_10 import EDGE, free_time, spells, strip
from chb.figlib import FULL, figure


@figure("b3-10-share-of-the-time", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two strips for 100 minutes. In the upper one, with one repressor, dark and light pieces of some minutes change, and 37 minutes are light. In the lower one, with ten repressors, nearly all is dark, with narrow light gaps, 6 minutes in all.")
def share_of_time(c):
    page(c, FULL, 2.3)
    x, w = 0.5, 12.4
    for y, seed, n, t in ((3.75, 5, 1, "one repressor"), (1.75, 17, 10, "ten repressors")):
        parts = spells(seed, n)
        strip(c, x, y, w, 0.8, parts)
        words(c, x, y + 1.15, t, "right")
        words(c, x + w, y + 1.15, f"free for {free_time(parts):.0f} of 100 minutes", "left")
    for m in range(0, 101, 20):
        u = x + w * m / 100
        c.segment((u, 1.45), (u, 1.33), color=EDGE, width=0.8)
        words(c, u, 1.05, str(m))
    c.segment((x, 1.45), (x + w, 1.45), color=EDGE, width=0.8)
    words(c, x + w, 0.45, "minutes", "left")
    words(c, x, 0.45, "dark: taken, light: free", "right", "mutedtext")
