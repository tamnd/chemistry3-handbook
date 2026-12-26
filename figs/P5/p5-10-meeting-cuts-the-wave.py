"""P5, Chapter 10, fig:wid-meeting. A molecule meets others, and its swing loses its step."""

import math

from _p5 import molecule
from _p5_10 import FLY, FULL, GREY, INK, LIFE, MEET, W, figure, page, say, says

H = 2.85
CUTS, STEPS = (0.0, 3.35, 7.9, 9.75, 12.6), (0.0, 2.3, 4.1, 0.9)
COLOURS = (FLY, MEET, FLY, MEET)


@figure("p5-10-meeting-cuts-the-wave", size=(FULL, H), kind="particles",
        alt="Above, a molecule on its way from left to right. Three times another molecule comes close, at different distances in time. Below, the swing of its charge: at each meeting the wave jumps to another place of its round, so it falls into four pieces of unequal length.")
def draw(c):
    page(c, FULL, H)
    x0, top = 0.5, 5.3
    path = [(x0 + 0.0, top - 0.3), (x0 + 3.35, top + 0.35), (x0 + 7.9, top - 0.35), (x0 + 9.75, top + 0.25), (x0 + 12.4, top - 0.2)]
    c.path(path, color=GREY, width=1.0, dash="dashed")
    for k in (1, 2, 3):
        x, y = path[k]
        up = 1 if y > top else -1
        c.arrow((x + 0.75, y + up * 1.05), (x + 0.2, y + up * 0.45), color=MEET, width=1.4)
        molecule(c, x + 1.15, y + up * 1.05, bond=0.55, light=True)
        c.segment((x, y - 0.35 * 1), (x, 2.75), color=GREY, width=0.8, dash="dotted")
    for t in (0.28, 5.6, 12.0):
        i = next(j for j in range(4) if CUTS[j] <= t <= CUTS[j + 1])
        f = (t - CUTS[i]) / (CUTS[i + 1] - CUTS[i])
        molecule(c, x0 + t, path[i][1] + f * (path[i + 1][1] - path[i][1]), bond=0.6)
    for k in range(4):
        a, b = CUTS[k], CUTS[k + 1]
        n = int((b - a) * 40)
        c.path([(x0 + a + (b - a) * j / n, 1.75 + 0.75 * math.sin(2 * math.pi * (a + (b - a) * j / n) / 0.62 + STEPS[k])) for j in range(n + 1)], color=COLOURS[k], width=1.5)
        c.arrow((x0 + (a + b) / 2, 0.62), (x0 + b - 0.05, 0.62), color=GREY, width=0.9)
        c.arrow((x0 + (a + b) / 2, 0.62), (x0 + a + 0.05, 0.62), color=GREY, width=0.9)
    say(c, x0 + 1.67, 0.25, "one piece", color=GREY)
    say(c, x0 + 5.6, 0.25, "a longer piece", color=GREY)
    says(c, W - 0.2, 0.25, "drawn, times invented")
