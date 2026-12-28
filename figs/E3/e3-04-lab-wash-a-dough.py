"""E3, Chapter 4, fig:egg-lab-dough. Four moments of the lab: the ball rests, is washed, is pulled, and the starch sinks."""

from _e3_04 import FULL, GREY, INK, PLATE, WATER, bowl, figure, lines, page, spline, tint, words

DOUGH = "#F1DDB8"


def hand(c, x, y, left=True, k=1.0):
    """Two fingers that come from the left (or the right) and end at (x, y)."""
    s = -1 if left else 1
    for d in (0.2, -0.2):
        c.path(spline([(x, y + d * 0.55 * k), (x + s * 0.35 * k, y + d * k * 1.3), (x + s * 0.95 * k, y + d * k * 1.5)]), color=INK, width=5.6)
        c.path(spline([(x, y + d * 0.55 * k), (x + s * 0.35 * k, y + d * k * 1.3), (x + s * 0.95 * k, y + d * k * 1.5)]), color="#E7C3A2", width=4.0)


@figure("e3-04-lab-wash-a-dough", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Four pictures. One, a ball of dough rests in a bowl. Two, fingers press the ball under water, and the water is white. Three, "
            "fingers of two hands pull a grey sticky strip. Four, a bucket with clear water above a white layer on the bottom.")
def lab(c):
    page(c, FULL, 2.4)
    for k, text in enumerate((("the ball", "rests"), ("washed: the", "water gets white"), ("the rest", "can be pulled"), ("the starch", "sinks"))):
        x = 1.75 + 3.35 * k
        words(c, x, 5.6, str(k + 1))
        lines(c, x, 0.95, text, pos="center")
        if k == 0:
            bowl(c, x, 1.7, 2.8, 1.6)
            c.circle((x, 2.5), 0.72, color=INK, fill=DOUGH, width=1.3, layer=PLATE)
        if k == 1:
            bowl(c, x, 1.7, 2.8, 1.6, 0.85, water="#E9EEF0")
            c.circle((x, 2.35), 0.5, color=INK, fill=DOUGH, width=1.2)
            for d in (-0.32, 0.32):
                line = spline([(x + 1.6 * d, 4.9), (x + 2.2 * d, 3.9), (x + 1.2 * d, 2.75)])
                c.path(line, color=INK, width=7.0)
                c.path(line, color="#E7C3A2", width=5.4)
        if k == 2:
            c.path(spline([(x - 0.85, 3.55), (x - 0.3, 3.2), (x + 0.3, 3.2), (x + 0.85, 3.55)]) + spline([(x + 0.85, 2.85), (x + 0.3, 2.95), (x - 0.3, 2.95), (x - 0.85, 2.85)]), closed=True, color=INK, fill="#D9C8A9", width=1.3, layer=PLATE)
            hand(c, x - 0.75, 3.2, True, 0.75)
            hand(c, x + 0.75, 3.2, False, 0.75)
        if k == 3:
            c.polygon([(x - 0.86, 1.72), (x + 0.86, 1.72), (x + 1.03, 3.7), (x - 1.03, 3.7)], color=None, fill=tint(WATER, 0.85), layer=PLATE)
            c.polygon([(x - 0.86, 1.72), (x + 0.86, 1.72), (x + 0.905, 2.2), (x - 0.905, 2.2)], color=GREY, fill="white", width=0.9)
            c.path([(x - 1.12, 4.6), (x - 0.88, 1.68), (x + 0.88, 1.68), (x + 1.12, 4.6)], color=INK, width=1.8)
            c.path(spline([(x - 1.12, 4.6), (x, 5.15), (x + 1.12, 4.6)]), color=GREY, width=1.2)
