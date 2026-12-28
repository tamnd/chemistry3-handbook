"""B3, Chapter 3, fig:pkg-opening. The nucleus of 10 micrometres and its 2.06 m of thread, both 22,000 times as large: a football of 22 cm and a thread of 45 km that is 44 micrometres thick."""

from _b3 import DNA, EDGE, page, tint
from _b3_01 import lines, words
from _b3_03 import heap
from chb.figlib import FULL, figure


@figure("b3-03-opening-thread-in-a-ball", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="Left: a ball of 22 centimetres, full of a tangled thin thread. One end of the thread comes out and runs over a flat land to a small town at the right, 45 kilometres away.")
def opening(c):
    page(c, FULL, 2.45)
    ground = 1.25
    c.polygon([(0.1, 0.1), (13.35, 0.1), (13.35, ground + 0.5), (10.5, ground + 0.72), (7.6, ground + 0.45), (4.0, ground + 0.6), (0.1, ground + 0.4)], fill="#EEF3E3", color=None)
    x, y, r = 2.35, 3.35, 2.1
    c.circle((x, y), r, fill="#F6F8FB", color=EDGE, width=1.6)
    way = heap((x, y), 1.85, 900, 0.09, 7, stiff=0.6)
    c.path(way, color=DNA, width=0.7)
    a = way[-1]
    out = [a, (4.0, 2.6), (4.7, 1.75), (5.6, 1.25), (6.7, 1.35), (7.7, 1.2), (8.7, 1.3), (9.6, 1.55), (10.5, 1.85), (11.2, 1.95)]
    def round_(p):
        pts = []
        for i in range(len(p) - 1):
            q = [p[max(0, i - 1)], p[i], p[i + 1], p[min(len(p) - 1, i + 2)]]
            for k in range(12):
                t = k / 12
                pts.append(tuple(0.5 * (2 * b + (e - d) * t + (2 * d - 5 * b + 4 * e - f) * t * t + (3 * b - d - 3 * e + f) * t ** 3) for d, b, e, f in zip(*q, strict=True)))
        return [*pts, p[-1]]
    c.path(round_(out), color=DNA, width=1.0)
    for u, w, h, roof in ((11.15, 0.5, 0.45, 0.28), (11.75, 0.42, 0.7, 0.25), (12.25, 0.55, 0.4, 0.3)):
        v = 1.95
        c.polygon([(u, v), (u + w, v), (u + w, v + h), (u, v + h)], fill="#F3E3D3", color=EDGE, width=0.9)
        c.polygon([(u - 0.06, v + h), (u + w + 0.06, v + h), (u + w / 2, v + h + roof)], fill="#C2705A", color=EDGE, width=0.9)
        c.polygon([(u + 0.12, v + 0.1), (u + 0.26, v + 0.1), (u + 0.26, v + 0.26), (u + 0.12, v + 0.26)], fill="#FDE68A", color=EDGE, width=0.5)
    words(c, x, 5.8, "the nucleus as a ball of 22 cm")
    words(c, 8.4, 2.35, "45 km of thread")
    words(c, 11.9, 3.45, "a town")
    lines(c, 8.4, 5.1, ("all of it 22,000 times as large:", "the thread is 0.04 mm thick,", "thinner than a hair"), colour="mutedtext")
    words(c, 6.7, 0.5, "not to scale from here to the town", colour="mutedtext")
