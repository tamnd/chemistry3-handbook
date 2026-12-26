"""B3, Chapter 7, fig:rnp-loops. A message on the strand of the gene with which it pairs: three places hold, and two stretches of the gene stand out as loops. Our own drawing after the idea of the pictures of 1977."""

from _b3 import DNA, RNA, page, tint
from _b3_01 import words
from _b3_07 import arc
from chb.figlib import FULL, figure


@figure("b3-07-loops-of-1977", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A thin line for the message runs along the bottom. The strand of the gene lies on it at three places, joined by short bars, and between them it leaves the message in a small loop and a large loop.")
def loops(c):
    page(c, FULL, 2.7)
    y, high = 1.75, 0.42
    runs = ((2.2, 4.2), (4.65, 7.1), (7.7, 10.6))
    for a, b in runs:
        for k in range(int((b - a) / 0.2) + 1):
            c.segment((a + 0.2 * k, y), (a + 0.2 * k, y + high), color=tint(DNA, 0.55), width=1.0)
    c.path([(0.9, 2.95), (1.6, 2.35), *[(a, y + high) for a in runs[0]], *arc(4.2, 4.65, y + high, 1.6, narrow=1.6), *[(a, y + high) for a in runs[1]], *arc(7.1, 7.7, y + high, 3.3, narrow=2.2),
            *[(a, y + high) for a in runs[2]], (11.4, 2.5), (12.4, 3.2)], color=DNA, width=2.2)
    c.path([(2.0, y), (10.8, y)], color=RNA, width=2.2)
    words(c, 1.9, y, r"$5^\prime$", "left")
    words(c, 10.9, y, r"$3^\prime$", "right")
    words(c, 6.0, 1.42, "the message", "below", RNA)
    words(c, 0.6, 3.3, "the strand of the gene", "right", DNA)
    words(c, 5.0, 4.35, "loop 1", colour="mutedtext")
    words(c, 9.3, 5.0, "loop 2: in the gene,", "right", "mutedtext")
    words(c, 9.3, 4.55, "not in the message", "right", "mutedtext")
    for k, (a, b) in enumerate(runs):
        words(c, (a + b) / 2, 0.55, f"piece {k + 1}")
        c.path([(a, 0.98), (a, 0.86), (b, 0.86), (b, 0.98)], color="mutedtext", width=0.8)
