"""P5, Chapter 10, fig:wid-short-ring. A free glass and a touched one, in three views."""

import math

from _p5_10 import FLY, FULL, GREY, INK, MEET, W, Graph, figure, page, say

H = 3.35


def glass(c, x, y, finger):
    c.polygon([(x - 0.62, y + 1.5), (x - 0.48, y), (x + 0.48, y), (x + 0.62, y + 1.5)], color=GREY, fill="#EAF2F8", width=1.6)
    c.rounded_rect(x - 1.1, y - 0.24, x + 1.1, y - 0.02, 0.08, color=GREY, fill="#F1F3F6", width=0.8)
    if finger:
        c.segment((x + 1.6, y + 1.55), (x + 0.75, y + 1.2), color="#B08968", width=8)
        c.circle((x + 0.73, y + 1.19), 0.13, n=20, color="#B08968", fill="#B08968")


@figure("p5-10-short-ring-wide-note", size=(FULL, H), kind="three-views",
        alt="Two rows with three pictures each. Upper row: a glass that nobody touches, a swing that dies slowly within two seconds, and a thin peak at 1000 hertz. Lower row: the glass with a finger on its outside, a swing that is gone after a tenth of a second, and a broad hill at 1000 hertz.")
def draw(c):
    page(c, FULL, H)
    for x, w in ((1.7, "what you do"), (6.0, "how the swing dies"), (10.9, "which tones are in it")):
        say(c, x, H * 2.54 - 0.3, w)
    for y, tau, colour, finger, words in ((4.75, 0.5, FLY, False, "0.6 Hz wide"), (0.95, 0.02, MEET, True, "16 Hz wide")):
        glass(c, 1.7, y + 0.55, finger)
        say(c, 1.7, y - 0.05, "a finger on it" if finger else "free")
        g = Graph(c, (3.9, y, 8.1, y + 2.75), (0, 1.0), (-1.1, 1.1))
        pts = [(k / 400, math.exp(-k / 400 / tau)) for k in range(401)]
        c.polygon(g.at(pts + [(a, -b) for a, b in reversed(pts)]), color=colour, fill=colour, width=0.6, opacity=0.35)
        c.segment((g.x(0), g.y(0)), (g.x(1), g.y(0)), color=GREY, width=0.8)
        c.segment((g.x(0), g.r[1]), (g.x(0), g.r[3]), color=GREY, width=1.0)
        for v, w in ((0, "0"), (0.5, "0.5"), (1, "1 s")):
            say(c, g.x(v), y - 0.3, w, color=GREY)
        s = Graph(c, (8.9, y, W - 0.35, y + 2.4), (960, 1040), (0, 1.05))
        n = [960 + 0.1 * k for k in range(801)]
        g2 = 1 / math.pi / tau
        p = [(v, 1 / (1 + (2 * (v - 1000) / g2) ** 2)) for v in n]
        s.area(p, colour, 0.8)
        s.line(p, colour, 1.5)
        s.frame(xticks=[(960, "960"), (1000, "1000"), (1040, "1040 Hz")], grid=False)
        say(c, s.x(1006), s.y(0.93), words, pos="right", color=INK)
