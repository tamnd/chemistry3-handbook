"""S2, Chapter 8, fig:six-problem-bentleys-day. Four pictures of a day of Wilson Bentley in the wrong order."""

from _s2 import SKY, Art, box, ground, hand, page, person
from _s2_08 import board, camera, farmer, flake, snow

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-08-problem-bentleys-day", size=(FULL, 3.6), kind="drawing",
        alt="Four pictures with letters. A: the farmer holds the board with the star at the camera. B: he holds an empty dark board into the "
            "falling snow. C: he looks at a black photograph with a white star. D: he looks at the board, and a star lies on it.")
def problem_bentleys_day(c):
    page(c, FULL, 3.6)
    a = Art(c)
    for k in range(4):
        x, y = 0.05 + 6.8 * (k % 2), 4.7 - 4.63 * (k // 2)
        b = (x, y, x + 6.56, y + 4.4)
        inside = k == 2
        ground(c, *b, floor=y + 0.9, wall="#FFF6E3" if inside else SKY, under="#E9D3AF" if inside else "#FFFFFF")
        if k == 1:
            snow(a, [(x + u, y + v) for u, v in ((1.4, 3.9), (2.0, 3.1), (0.6, 2.7), (1.3, 2.4), (3.0, 4.0), (5.0, 3.8), (5.9, 2.9), (5.4, 1.8), (6.1, 4.0))], 0.08)
        left, right = {0: ((-1.0, 2.0), (2.0, 3.1)), 1: ((-2.1, 2.5), (1.0, 2.0)), 2: ((-1.2, 2.2), (1.2, 2.2)), 3: ((-1.35, 2.2), (1.35, 2.2))}[k]
        if k == 0:
            camera(Art(c, (x + 5.0, y + 0.45), 0.72))
        m = person(c, "farmer", (x + (2.0 if k == 0 else 3.7), y + 0.4), 0.42, left=left, right=right, look=((0.9, -0.3), (-0.9, -0.7), (0, -1), (0, -1))[k])
        farmer(m)
        if k == 0:
            board(Art(c, (x + 3.45, y + 2.1), 0.5))
        elif k == 1:
            board(Art(c, (x + 2.2, y + 1.75), 0.62), star=False)
        elif k == 2:
            a.shape(box(x + 3.05, y + 1.05, x + 4.35, y + 2.2, 0.03), "#FFFFFF", "#3A3F4A", 1.0)
            a.shape(box(x + 3.13, y + 1.13, x + 4.27, y + 2.12, 0.02), "#000000", None)
            flake(Art(c, (x + 3.7, y + 1.62), 0.38), [(0.0, 0.6, 0.16, 0.4), (0.6, 1.15, 0.14, 0.0)], edge="#FFFFFF", rim=0.02)
            hand(m, "farmer", (-1.2, 2.2))
            hand(m, "farmer", (1.2, 2.2))
        else:
            board(Art(c, (x + 3.7, y + 1.7), 0.75))
            hand(m, "farmer", (-1.35, 2.2))
            hand(m, "farmer", (1.35, 2.2))
        a.c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
        c.text((x + 0.45, y + 3.9), rf"\textbf{{{'ABCD'[k]}}}", size="LARGE")
