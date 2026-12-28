"""B3, Chapter 11, fig:gtl-two-sources. A ring and a thread of another owner, both opened with ends that fit, and the ring of the two."""

from _b3 import page
from _b3_01 import words
from _b3_11 import GUEST, HOST, SEAM, arc, bar, round_dna, scissors
from chb.figlib import FULL, figure


def tails(c, x, y, r, a, b, colour):
    """The free letters at the ends of an open ring: one circle more, the inner one or the outer one."""
    for p, q, d in ((a - 14, a, 0.08), (b, b + 14, -0.08)):
        c.path(arc(x, y, r + d, p, q, 8), color=colour, width=2.6)


@figure("b3-11-two-sources-one-ring", size=(FULL, 2.35), aspect="auto", kind="story",
        alt="Three stages. First a blue ring of DNA with scissors at its top, and a brown thread with scissors at two places. Then the ring is open and the brown piece has free ends on both sides that fit those of the ring. Last one ring, blue with a brown part, with two marked seams.")
def two_sources(c):
    page(c, FULL, 2.35)
    y = 2.45
    round_dna(c, 1.85, 3.1, 0.95, ((0, 360, HOST),))
    scissors(c, 1.85, 4.25, 0.5, -90)
    bar(c, 0.35, 3.35, 0.5, colour=GUEST)
    for x in (1.1, 2.6):
        scissors(c, x, 1.02, 0.42, -90)
    c.arrow((3.75, 2.3), (4.75, 2.3), width=1.2)
    round_dna(c, 6.75, y - 0.35, 1.1, ((40, 320, HOST),))
    tails(c, 6.75, y - 0.35, 1.1, 40, 320, HOST)
    bar(c, 6.2, 7.3, y + 1.75, 0.42, -0.42, GUEST)
    for x in (5.95, 7.55):
        c.arrow((x, y + 1.6), (x + (0.18 if x < 6 else -0.18), y + 1.02), color="mutedtext", width=0.9)
    c.arrow((8.75, 2.3), (9.75, 2.3), width=1.2)
    round_dna(c, 11.6, y, 1.25, ((40, 320, HOST), (-40, 40, GUEST)))
    for a in (-40, 40):
        p, q = arc(11.6, y, 1.0, a, a, 1)[0], arc(11.6, y, 1.55, a, a, 1)[0]
        c.segment(p, q, color=SEAM, width=2.0)
    words(c, 12.75, y + 1.35, "seam", "right", SEAM)
    for x, t in ((1.85, "two owners"), (6.75, "ends that fit"), (11.6, "one ring")):
        words(c, x, 5.62, t)
