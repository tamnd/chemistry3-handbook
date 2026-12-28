"""B3, Chapter 11, fig:gtl-ligase-closes. The three steps of a DNA ligase at one seam: AMP on the enzyme, AMP on the 5' phosphate, the bond. The two strands are bars, and the letters are left out."""

from _b3 import EDGE, PHOSPHORUS, page, tint
from _b3_01 import words
from _b3_11 import HOST, KNIFE, SEAM, block
from chb.figlib import FULL, figure

AMP = "#7C3AED"


def ball(c, x, y, text, colour, r=0.24):
    c.circle((x, y), r, fill=tint(colour, 0.75), color=colour, width=1.1)
    words(c, x, y, text)


def amp(c, x, y):
    c.rounded_rect(x, y - 0.27, x + 1.0, y + 0.27, 0.1, fill=tint(AMP, 0.8), color=AMP, width=1.1)
    words(c, x + 0.5, y, "AMP")


def phosphate(c, x, y):
    ball(c, x, y, "P", PHOSPHORUS)


def seam(c, x, y, shut=False):
    """The upper strand with its gap, the lower one whole. Gives the places of the OH group and of the phosphate."""
    w = 4.0
    for k in range(20):
        p = x + (k + 0.5) * w / 20
        if shut or abs(p - x - w / 2) > 0.55:
            c.segment((p, y + 0.1), (p, y + 0.95), color="#B6BCC4", width=1.0)
    block(c, x, x + w, y - 0.1, y + 0.1, HOST, None)
    a, b = x + w / 2 - 0.55, x + w / 2 + 0.55
    block(c, x, a, y + 0.95, y + 1.15, HOST, None)
    block(c, b, x + w, y + 0.95, y + 1.15, HOST, None)
    return (a, y + 1.05), (b, y + 1.05)


@figure("b3-11-ligase-closes", size=(FULL, 2.75), aspect="auto", kind="mechanism",
        alt="Three drawings. 1: the enzyme takes AMP from ATP, and two phosphates leave. 2: at the gap in the upper strand AMP goes to the phosphate of the right piece. 3: an arrow runs from the OH group of the left piece to this phosphate, AMP leaves, and the strand is whole.")
def ligase(c):
    page(c, FULL, 2.75)
    for x, t in ((0.15, "1. charge the enzyme"), (4.75, "2. charge the phosphate"), (9.3, "3. close the bond")):
        words(c, x, 6.55, t, "right")
    y = 4.55
    amp(c, 0.25, y)
    for k in range(2):
        c.segment((1.25 + 0.48 * k, y), (1.35 + 0.48 * k, y), color=EDGE, width=1.2)
        phosphate(c, 1.55 + 0.52 * k, y)
    words(c, 1.2, y + 0.65, "ATP", colour="mutedtext")
    c.circle((1.2, 1.75), 0.75, fill=tint(KNIFE, 0.75), color=KNIFE, width=1.3)
    words(c, 1.2, 1.75, "ligase")
    c.arrow((0.75, y - 0.4), (1.95, 2.45), color="ink", width=1.0)
    amp(c, 2.15, 1.75)
    c.segment((1.95, 1.75), (2.15, 1.75), color=EDGE, width=1.4)
    c.arrow((2.35, y - 0.3), (3.1, 3.75), color="mutedtext", width=0.9)
    phosphate(c, 3.35, 3.4)
    c.segment((3.59, 3.4), (3.63, 3.4), color=EDGE, width=1.2)
    phosphate(c, 3.87, 3.4)
    a, b = seam(c, 4.75, 1.3)
    words(c, a[0] - 0.05, a[1] + 0.45, "OH", "left")
    c.segment(a, (a[0] + 0.14, a[1] + 0.3), color=EDGE, width=1.2)
    phosphate(c, b[0] - 0.24, b[1] + 0.0)
    amp(c, b[0] - 0.75, b[1] + 1.0)
    c.segment((b[0] - 0.24, b[1] + 0.24), (b[0] - 0.24, b[1] + 0.73), color=EDGE, width=1.4)
    c.arrow((b[0] + 0.9, 5.15), (b[0] + 0.05, b[1] + 1.45), color="ink", width=1.0)
    words(c, b[0] + 0.55, 5.4, "from the enzyme")
    a, b = seam(c, 9.3, 1.3)
    words(c, a[0] - 0.05, a[1] + 0.45, "OH", "left")
    c.segment(a, (a[0] + 0.14, a[1] + 0.3), color=EDGE, width=1.2)
    phosphate(c, b[0] - 0.24, b[1])
    amp(c, b[0] + 0.55, b[1] + 1.65)
    c.path([(a[0] - 0.3, a[1] + 0.75), (a[0] + 0.2, a[1] + 1.15), (b[0] - 0.3, b[1] + 0.32)], color=SEAM, width=1.7, smooth=True)
    c.arrow((b[0] - 0.36, b[1] + 0.5), (b[0] - 0.29, b[1] + 0.3), color=SEAM, width=1.7)
    c.arrow((b[0] - 0.1, b[1] + 0.35), (b[0] + 0.6, b[1] + 1.3), color="mutedtext", width=0.9)
    words(c, 11.3, 0.55, "then the strand is whole", colour="mutedtext")
    words(c, 6.75, 0.55, "the gap in one strand", colour="mutedtext")
