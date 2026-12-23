"""P4, Chapter 10, fig:whl-error-list-of-steps. The steps read as a list, and the ring that they make."""

from _p4_10 import BACK, FORWARD, FULL, GREY, HIDDEN, page, pill, ring, way

from chb.figlib import figure


@figure("p4-10-error-list-of-steps", size=(FULL, 2.75), kind="drawing",
        alt="Left, with a cross: four boxes under each other, start, step 2, step 3, end, joined by arrows, and the words: once, and out. Right, with "
            "a tick: the start leads into a ring of step 2 and step 3 with the words about 200 times, and one way leads out to the end.")
def slip(c):
    page(c, FULL, 2.75)
    ys = (5.45, 4.2, 2.95, 1.7)
    for i, (y, words, colour) in enumerate(zip(ys, ("start", "step 2", "step 3", "end"), (HIDDEN, FORWARD, FORWARD, GREY), strict=True)):
        pill(c, 2.5, y, words, colour, 1.1, 0.36)
        if i:
            way(c, (2.5, ys[i - 1] - 0.4), (2.5, y + 0.42), color="ink", width=1.2)
    c.text((2.5, 0.65), "once, and out", pos="center", color=BACK)
    c.text((2.5, 6.55), "the wrong reading", pos="center", color=BACK)
    c.text((9.3, 6.55), "what happens", pos="center", color=FORWARD)
    p, r = (9.3, 3.55), 1.45
    ring(c, p, r, 45, -45)
    ring(c, p, r, -135, -225)
    pill(c, p[0], p[1] + r, "step 2", FORWARD, 0.8, 0.36)
    pill(c, p[0], p[1] - r, "step 3", FORWARD, 0.8, 0.36)
    c.text(p, "about 200 times", pos="center")
    pill(c, 6.15, p[1] + r, "start", HIDDEN, 0.7, 0.36)
    way(c, (6.95, p[1] + r), (8.4, p[1] + r), color="ink", width=1.2)
    pill(c, 12.5, p[1] - r, "end", GREY, 0.7, 0.36)
    way(c, (10.2, p[1] - r), (11.7, p[1] - r), color="ink", width=1.2)
    c.text((9.3, 0.65), "in, round and round, and out", pos="center", color=FORWARD)
