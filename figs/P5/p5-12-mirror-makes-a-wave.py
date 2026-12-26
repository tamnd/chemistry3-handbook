"""P5, Chapter 12, fig:ftr-mirror. The mirror, the two halves of the light, and the signal, for three places of the mirror."""

import math

from _p5_10 import FULL, GREY, INK, Graph, W, figure, page, rect, say, says

H = 3.5
A, B = "#1D4ED8", "#0F766E"
PLACES = ((0.0, "0", "0"), (1.25, "1.25", "2.5"), (2.5, "2.5", "5"))       # the way of the mirror and the difference of the ways, µm, for 2000 1/cm


@figure("p5-12-mirror-makes-a-wave", size=(FULL, H), kind="three-views",
        alt="Three rows for three places of the mirror, 0, 1.25 and 2.5 micrometres. In each row stand the mirror, the two halves of the light at the detector, and the signal with a dot. At 0 the halves are in step and the dot is at the top. At 1.25 they are half a wave apart and the dot is at zero. At 2.5 they are in step again.")
def draw(c):
    page(c, FULL, H)
    top = H * 2.54 - 0.35
    for x, words in ((0.3, "the mirror"), (4.3, "the two halves at the detector"), (9.35, "the signal")):
        say(c, x, top, words, pos="right")
    for k, (d, mirror, delta) in enumerate(PLACES):
        y = 6.55 - 2.35 * k
        x = 1.9 + 0.55 * d
        c.segment((1.9, y - 0.7), (1.9, y + 0.7), color=GREY, width=0.9, dash="dashed")
        rect(c, x, y - 0.6, x + 0.18, y + 0.6, GREY, "#9CA3AF", 0.9)
        c.arrow((0.4, y + 0.15), (x - 0.05, y + 0.15), color=B, width=1.5)
        c.arrow((x - 0.05, y - 0.15), (0.4, y - 0.15), color=B, width=1.5)
        say(c, 0.4, y - 0.95, f"way of the mirror {mirror} µm", pos="right", color=GREY)
        g = Graph(c, (4.3, y - 0.6, 8.5, y + 0.6), (0, 10), (-1.1, 1.1))
        v = [j / 20 for j in range(201)]
        g.line([(t, math.cos(2 * math.pi * t / 5)) for t in v], A, 2.2)
        g.line([(t, math.cos(2 * math.pi * (t - 2 * d) / 5)) for t in v], B, 1.6, "dashed")
        say(c, 4.3, y - 0.95, f"difference {delta} µm", pos="right", color=GREY)
        s = Graph(c, (9.35, y - 0.6, W - 0.35, y + 0.6), (0, 7.5), (0, 1.12))
        s.line([(t, 0.5 + 0.5 * math.cos(2 * math.pi * t / 5)) for t in [j / 20 for j in range(151)]], INK, 1.4)
        s.frame((), (), grid=False)
        s.dot(2 * d, 0.5 + 0.5 * math.cos(2 * math.pi * 2 * d / 5), 0.14, "#C2410C")
    s.frame((), [(0, "0"), (2.5, "2.5"), (5, "5"), (7.5, "7.5")], grid=False)
    say(c, W - 0.35, 0.55, "difference, µm", pos="left", color=GREY)
    says(c, 4.3 + 2.1, 0.3, "calculated")
