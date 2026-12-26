"""B3, Chapter 12, fig:pcr-paper-strips. The strips of the paper lab: 30 fields, the red primer on 8 to 11, the blue one on 20 to 23."""

from _b3 import GREY, page, tint
from _b3_01 import words
from _b3_12 import TO_LEFT, TO_RIGHT
from chb.figlib import FULL, figure

S, X0 = 0.36, 2.05


def strip(c, y, a, b, up, mark=(), colour="white"):
    """The fields a to b; mark is a list of (first, last, colour)."""
    for n in range(a, b + 1):
        ink = next((k for p, q, k in mark if p <= n <= q), None)
        x = X0 + S * (n - 1)
        c.polygon([(x, y - 0.22), (x + S, y - 0.22), (x + S, y + 0.22), (x, y + 0.22)], fill=tint(ink, 0.45) if ink else colour, color=GREY, width=0.6)
        if n in (a, b, 8, 11, 20, 23):
            c.text((x + S / 2, y), str(n), gap=0)
    left, right = X0 + S * (a - 1), X0 + S * b
    c.text((left - 0.08, y), r"$5^\prime$" if up else r"$3^\prime$", pos="left", gap=1)
    c.text((right + 0.08, y), r"$3^\prime$" if up else r"$5^\prime$", pos="right", gap=1)


@figure("b3-12-paper-strips", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="Strips of 30 numbered fields. Above, the two old strips with the places of the primers: the red one covers the fields 8 to 11, the blue one 20 to 23. Below, the table after cycle 1: the upper old strip with a new strip from 23 down to 1 that begins with blue, and the lower old strip with a new strip from 8 to 30 that begins with red.")
def paper_strips(c):
    page(c, FULL, 3.3)
    words(c, 0.1, 8.0, "The two old strips and the places of the primers", "right", "mutedtext")
    pale = "#F3F4F6"
    strip(c, 7.35, 1, 30, True, colour=pale)
    strip(c, 6.05, 1, 30, False, colour=pale)
    strip(c, 6.86, 20, 23, False, [(20, 23, TO_LEFT)])
    strip(c, 6.54, 8, 11, True, [(8, 11, TO_RIGHT)])
    words(c, 0.1, 5.2, "On the table after cycle 1", "right", "mutedtext")
    strip(c, 4.45, 1, 30, True, colour=pale)
    strip(c, 3.9, 1, 23, False, [(20, 23, TO_LEFT)])
    strip(c, 2.35, 8, 30, True, [(8, 11, TO_RIGHT)])
    strip(c, 1.8, 1, 30, False, colour=pale)
    words(c, 0.1, 4.45, "old", "right")
    words(c, 0.1, 3.9, "new", "right")
    words(c, 0.1, 2.35, "new", "right")
    words(c, 0.1, 1.8, "old", "right")
    words(c, X0, 0.85, "A new strip begins with four coloured fields and ends where its pattern ends.", "right", GREY)
