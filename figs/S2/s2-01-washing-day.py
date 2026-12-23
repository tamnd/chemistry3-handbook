"""S2, Chapter 1, fig:pud-washing-day. Washing day: four things hang spread out on a line, two lie folded or in a heap."""

from _s2 import CM, INK, Art, box, cloud, drop, gust, page, peg, sock, thing, yard
from _s2_01 import cloths, grass

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-washing-day", size=(FULL, 3.4), kind="drawing",
        alt="A yard with a washing line between two posts, with the Sun and the wind. A purple shirt, a yellow towel, grey trousers and a red sock hang on "
            "the line. On a bench under the line lie a towel that is folded four times and a towel in a heap. All six things drip.")
def washing_day(c):
    page(c, FULL, 3.4)
    h = CM * 3.4 - 0.05
    yard(c, (0.05, 0.05, 13.41, h), 2.6, sun=(12.4, h - 0.95))
    a = Art(c)
    grass(a, (0.9, 2.6, 11.4, 12.8), 2.65)
    cloud(Art(c, (2.0, h - 1.35), 0.8))
    for x in (0.75, 12.7):
        a.shape(box(x - 0.13, 1.7, x + 0.13, 7.0, 0.05), "#DDAE74", "#7A4B22", 1.4)
    line = [(0.75, 6.75), (4.0, 6.5), (6.7, 6.42), (9.4, 6.5), (12.7, 6.75)]
    thing(Art(c, (2.6, 4.1), 0.82), "shirt", "cloth")
    cloths(Art(c, (5.35, 3.6), 1.32), "open", wet=False)
    q = Art(c, (8.15, 6.45))
    q.shape([(-0.75, 0.05), (0.75, 0.05), (0.95, -2.55), (0.22, -2.55), (0.0, -0.95), (-0.22, -2.55), (-0.95, -2.55)], "#A9B4C2", "#46505C", 1.5)
    q.stroke([(-0.76, -0.25), (0.76, -0.25)], "#46505C", 1.2, soft=False)
    sock(Art(c, (10.5, 6.5), 1.15))
    a.stroke(line, INK, 2.0)
    for x in (2.0, 3.2, 4.5, 6.2, 7.6, 8.7, 10.5):
        peg(Art(c, (x, 6.5 if 3 < x < 9.5 else 6.6), 1.25))
    for p in ((2.2, 3.75), (3.0, 3.6), (4.8, 3.55), (5.9, 3.65), (7.5, 3.6), (8.8, 3.65), (10.6, 4.2), (11.25, 4.3)):
        drop(a, p, 0.1)
    gust(Art(c, (10.2, 7.5), 1.0), 1.0)
    for x in (3.5, 9.3):
        a.shape(box(x, 0.3, x + 0.3, 1.15, 0.03), "#D2A067", "#7A4B22", 1.3)
    a.shape(box(3.0, 1.05, 10.1, 1.4, 0.06), "#DDAE74", "#7A4B22", 1.4)
    cloths(Art(c, (4.75, 1.38), 1.15), "fold")
    cloths(Art(c, (8.2, 1.38), 1.2), "heap")
    for p in ((4.2, 0.85), (5.2, 0.7), (7.8, 0.8), (8.7, 0.65)):
        drop(a, p, 0.1)
