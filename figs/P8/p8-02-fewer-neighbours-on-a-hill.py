import math

from _p8 import ATTRACT, EDGE, GREY, STRUT, WATER, ball, page

from chb.figlib import FULL, MARK, figure

COLOURS = "real"
S = 0.72


def places(start):
    """A net with six neighbours for each place; its first direction is `start` degrees."""
    a, b = [(S * math.cos(math.radians(start + d)), S * math.sin(math.radians(start + d))) for d in (0, 60)]
    return [(i * a[0] + j * b[0], i * a[1] + j * b[1]) for i in range(-7, 8) for j in range(-7, 8)]


@figure("p8-02-fewer-neighbours-on-a-hill", size=(FULL, 2.4), kind="particles",
        alt="Three heaps of round molecules with one dark molecule at the edge of each. On the hill it has lines to three neighbours, "
            "at the flat edge to four, and in the hollow to five.")
def hill(c):
    page(c, FULL, 2.4)
    t = math.tan(math.radians(30))
    for x, start, inside, words, want in ((2.3, 30, lambda p: p[1] <= -abs(p[0]) * t + 0.01, "hill", 3), (6.7, 0, lambda p: p[1] <= 0.01, "flat", 4),
                                          (11.1, 30, lambda p: p[1] <= abs(p[0]) * t + 0.01, "hollow", 5)):
        y = 4.15 if words != "hollow" else 3.45
        near = 0
        for p in places(start):
            if not inside(p) or abs(p[0]) > 1.75 or y + p[1] < 1.65 or p[1] > 1.0:
                continue
            d = math.hypot(*p)
            ball(c, x + p[0], y + p[1], 0.31, WATER, 0.15 if d < 0.01 else 0.78, edge=EDGE)
            if 0.01 < d < 1.01 * S:
                near += 1
                c.segment((x, y), (x + p[0], y + p[1]), color=ATTRACT, width=2.2, layer=MARK + 1)
        assert near == want
        c.text((x, 5.45), STRUT + words)
        c.text((x, 0.75), STRUT + f"{('three', 'four', 'five')[want - 3]} neighbours", color=GREY)
