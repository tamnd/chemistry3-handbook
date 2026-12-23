"""B1, Chapter 6, fig:hbn-check-iron. Four drawings of a haem from the side: two measured states and two wrong ones."""

from _b1 import page
from _b1_06 import BLUE, BRIGHT, IRON, math, side, words
from chb.figlib import FULL, figure

H = 1.95


@figure("b1-06-check-iron", size=(FULL, H), kind="structure",
        alt="Four drawings A to D of a ring from the side as a line with an iron atom. A: the iron in the line, histidine below, and two single oxygen atoms on it that are not joined. B: the iron below the line with the histidine under it, and nothing above. C: the iron in the line, histidine below, and a leaning pair of joined oxygen atoms above. D: nothing below, and the histidine above beside a pair of oxygen atoms.")
def f(c):
    page(c, FULL, H)
    for k, x in enumerate((1.75, 5.05, 8.4, 11.75)):
        y = 2.75
        words(c, (x - 1.3, 4.45), "ABCD"[k], "center", "ink")
        if k == 1:
            side(c, x, y, 1.0, False)
        elif k == 2:
            side(c, x, y, 1.0, True)
        elif k == 0:
            for s in (-1, 1):
                c.segment((x, y), (x + 0.62 * s, y + 0.72), color="ink", width=1.4)
            side(c, x, y, 1.0, False, down=0.0)
            for s in (-1, 1):
                c.circle((x + 0.62 * s, y + 0.72), 0.17, fill=BRIGHT, color="white", width=0.6)
        else:
            a, b = (x - 0.45, y + 0.62), (x + 0.5, y + 0.62)
            c.segment((x, y), a, color="ink", width=1.4)
            c.segment((x, y), b, color="ink", width=1.4)
            c.segment(b, (b[0] + 0.42, b[1] + 0.3), color="ink", width=1.8)
            ring = [(a[0] - 0.24 + 0.32 * math.cos(math.radians(-52 + 72 * j)), a[1] + 0.26 + 0.32 * math.sin(math.radians(-52 + 72 * j))) for j in range(5)]
            c.polygon(ring, color="ink", width=1.3, fill="white")
            c.circle(ring[0], 0.1, fill=BLUE, color=None)
            words(c, (a[0] - 0.24, a[1] + 0.62), "His", "above")
            side(c, x, y, 1.0, False, his=False, down=0.0)
            for p in (b, (b[0] + 0.42, b[1] + 0.3)):
                c.circle(p, 0.17, fill=BRIGHT, color="white", width=0.6)
    for x, colour, name in ((3.6, IRON, "iron"), (5.6, BRIGHT, "oxygen atom"), (8.7, BLUE, "nitrogen atom")):
        c.circle((x, 0.3), 0.13, fill=colour, color=None)
        words(c, (x + 0.13, 0.3), name)
