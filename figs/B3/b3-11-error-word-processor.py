"""B3, Chapter 11, fig:gtl-error. A cursor in a text, crossed out, and ends that drift, meet and part, with one ligase. The places of the pieces are chosen."""

import math

from _b3 import EDGE, GREY, WRONG, page, tint
from _b3_01 import panel, words
from _b3_11 import GUEST, HOST, KNIFE, block
from chb.figlib import FULL, figure


def tilted(c, x, y, w, turn, colour, left, right):
    """A short double strand with a free end on each side, turned round its middle; positive makes the upper strand longer."""
    t = math.radians(turn)
    def at(u, v):
        return x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t)
    for k in range(round(w / 0.17)):
        u = -w / 2 + (k + 0.5) * 0.17
        c.segment(at(u, -0.12), at(u, 0.12), color="#B6BCC4", width=0.9)
    f = 0.36
    for v, a, b in ((0.12, f * (left > 0), f * (right > 0)), (-0.12, f * (left < 0), f * (right < 0))):
        c.segment(at(-w / 2 - a, v), at(w / 2 + b, v), color=colour, width=3.4)


@figure("b3-11-error-word-processor", size=(FULL, 2.2), aspect="auto", kind="story",
        alt="Left: a line of letters with a cursor that puts a word in, crossed out. Right: many short pieces of DNA in two colours that lie in all directions. Two of them have met with their free ends, arrows show that they come and go, and a ligase is near.")
def error(c):
    page(c, FULL, 2.2)
    panel(c, 0.1, 0.35, 4.7, 5.1)
    for k, t in enumerate(("GCATTGCA", "GTCC", "TTACGGAT")):
        words(c, 0.6, 4.3 - 1.05 * k, t, "right")
    c.rounded_rect(1.75, 2.95, 3.35, 3.55, 0.08, fill=tint(GUEST, 0.75), color=GUEST, width=1.0)
    words(c, 2.55, 3.25, "GAATTC")
    c.segment((3.5, 2.9), (3.5, 3.6), color="ink", width=1.6)
    words(c, 2.4, 1.0, "paste here")
    for p, q in (((0.3, 0.55), (4.5, 4.9)), ((0.3, 4.9), (4.5, 0.55))):
        c.segment(p, q, color=WRONG, width=2.4)
    panel(c, 5.1, 0.35, 13.36, 5.1)
    for x, y, w, turn, ink, a, b in ((6.1, 4.3, 1.0, 25, HOST, 1, -1), (6.25, 1.4, 1.1, -50, GUEST, 1, -1), (7.7, 2.2, 0.9, 80, HOST, 1, -1), (8.5, 4.45, 0.9, -12, GUEST, 1, -1), (8.3, 0.95, 1.0, 10, HOST, 1, -1),
                                     (12.5, 4.25, 1.0, 60, GUEST, 1, -1), (11.3, 0.95, 0.9, -15, GUEST, 1, -1), (12.75, 1.7, 0.9, 95, HOST, 1, -1)):
        tilted(c, x, y, w, turn, ink, a, b)
    tilted(c, 9.35, 2.85, 1.0, 0, HOST, 0, -1)
    tilted(c, 10.71, 2.85, 1.0, 0, GUEST, 1, 0)
    c.circle((10.05, 3.75), 0.42, fill=tint(KNIFE, 0.7), color=KNIFE, width=1.1)
    words(c, 10.65, 3.95, "ligase", "right", KNIFE)
    c.arrow((10.05, 2.2), (11.0, 2.2), color=EDGE, width=1.0, both=True)
    words(c, 10.0, 1.8, "meet and part", colour=GREY)
