"""T1, Chapter 2, the lab. Where the things stand: a view from the front."""

from _t1 import BACK, GREY, WATER, page, tint, words
from _t1_02 import jug, stream, tap

from chb.figlib import FULL, figure

H = 2.6


@figure("t1-02-lab-jug-at-the-tap", size=(FULL, H), kind="drawing",
        alt="A kitchen worktop seen from the front. In the middle a basin with a tap over it, and a measuring jug of plastic under the running tap. On the left, away from the basin, a phone with a stopwatch lies on the dry worktop beside a cloth and a sheet with a pencil. On the right of the basin stands a small bucket.")
def way(c):
    page(c, FULL, H)
    top = 2.0
    c.path([(0.2, top), (5.3, top), (5.5, 0.55), (9.3, 0.55), (9.5, top), (13.25, top), (13.25, top - 0.25), (9.75, top - 0.25), (9.5, 0.3), (5.3, 0.3), (5.05, top - 0.25),
            (0.2, top - 0.25)], closed=True, width=1.1, fill=tint(GREY, 0.6), layer=BACK)
    tap(c, 7.1, 4.55, 0.95, wall=1.9)
    stream(c, 7.1, 1.35, 4.55, 0.1)
    jug(c, 6.25, 0.75, 1.55, 1.9, 0.35)
    words(c, 5.9, 4.3, ["jug of plastic,", "1 L"], pos="left")
    c.segment((5.6, 3.75), (6.2, 2.65), width=0.7)
    # the phone lies on the worktop, drawn a little from above
    c.path([(0.7, top + 0.05), (2.5, top + 0.05), (2.75, top + 0.5), (0.95, top + 0.5)], closed=True, width=1.1, fill=tint(GREY, 0.3))
    c.path([(0.93, top + 0.12), (2.37, top + 0.12), (2.54, top + 0.43), (1.1, top + 0.43)], closed=True, width=0.6, fill="white")
    words(c, 1.75, 3.6, ["phone with a", "stopwatch, dry"])
    c.segment((1.75, 3.1), (1.75, top + 0.6), width=0.7)
    c.path([(3.1, top + 0.03), (4.6, top + 0.03), (4.8, top + 0.4), (3.3, top + 0.4)], closed=True, width=0.9, fill="white")
    for k in range(3):
        c.segment((3.35 + 0.05 * k, top + 0.12 + 0.09 * k), (4.45 + 0.05 * k, top + 0.12 + 0.09 * k), color=GREY, width=0.6)
    words(c, 3.95, 1.35, "paper")
    # the bucket
    c.path([(10.5, top + 1.5), (10.75, top + 0.02), (12.05, top + 0.02), (12.3, top + 1.5)], closed=True, width=1.2, fill=tint(WATER, 0.88))
    c.path([(10.5, top + 1.5), (10.75, top + 2.1), (11.4, top + 2.35), (12.05, top + 2.1), (12.3, top + 1.5)], width=0.9)
    words(c, 11.4, top + 0.75, "bucket")
    words(c, 11.4, 5.3, ["5 L or less,", "beside you,", "emptied at once"], colour="mutedtext")
    words(c, 2.5, 5.6, "cold water only", colour=WATER)
