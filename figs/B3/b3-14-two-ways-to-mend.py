"""B3, Chapter 14, fig:cpr-two-ways. A cut is joined, or it is filled along a second DNA with the same text."""

from _b3 import EDGE, GREY, RIGHT, page
from _b3_01 import panel, words
from _b3_14 import field, ladder
from _b3_strand import primer
from chb.figlib import FULL, figure, tint

ORANGE, BLUE = "#B45309", "#1E3A8A"


@figure("b3-14-two-ways-to-mend", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two panels, each with three steps under each other. Left, glue the ends: a cut double strand, then two enzymes on the trimmed ends, then one double strand with an orange seam and some letters less. Right, copy a pattern: the same cut, then the broken ends lie above a second green double strand and a new piece is written along it, then two whole double strands with the same text.")
def two_ways(c):
    page(c, FULL, 3.0)
    for x0, head, ink in ((0.08, "Glue the ends", ORANGE), (6.8, "Copy a pattern", RIGHT)):
        panel(c, x0, 0.1, x0 + 6.55, 7.5, ink, 0.97)
        words(c, x0 + 3.27, 7.12, head, colour=ink)
        a, b, mid = x0 + 0.4, x0 + 6.15, x0 + 3.27
        ladder(c, a, mid - 0.15, 6.2)
        ladder(c, mid + 0.15, b, 6.2)
        words(c, mid, 5.62, "cut", colour=GREY)
        for y in (5.62, 2.75):
            c.arrow((a + 0.15, y + 0.18), (a + 0.15, y - 0.3), color=EDGE, width=1.4)
        if ink == ORANGE:
            y = 4.2
            ladder(c, a + 0.15, mid - 0.32, y)
            ladder(c, mid + 0.32, b - 0.15, y)
            for s in (-1, 1):
                c.circle((mid + 0.5 * s, y), 0.52, fill=tint(ORANGE, 0.74), color=ORANGE, width=1.2)
            words(c, mid, y - 0.85, "enzymes hold the ends and trim them", colour=GREY)
            y = 1.55
            ladder(c, a + 0.25, b - 0.25, y)
            field(c, mid - 0.13, mid + 0.13, y, 0.64, "#FDE7C8", ORANGE)
            words(c, mid, y - 0.7, "one DNA again, some letters are missing", colour=ORANGE)
        else:
            y, low = 4.55, 3.55
            ladder(c, a, mid - 0.75, y)
            ladder(c, mid + 0.75, b, y)
            primer(c, mid - 0.72, mid + 0.7, y - 0.25, colour="#B45309", height=0.1)
            ladder(c, a, b, low, colour=RIGHT)
            for j in range(6):
                u = mid - 0.6 + 0.22 * j
                c.segment((u, y - 0.32), (u, low + 0.27), color="#D6B48C", width=0.8)
            words(c, mid, low - 0.6, "a second DNA with the same text", colour=RIGHT)
            ladder(c, a, b, 1.95)
            ladder(c, a, b, 1.2, colour=RIGHT)
            words(c, mid, 0.62, "both are whole, no letter is missing", colour=RIGHT)
