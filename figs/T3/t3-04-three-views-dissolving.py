"""T3, Chapter 4, fig:svt-three-views. Sugar in water: seen, drawn as molecules, and written in the account."""

import math

from _t3 import GONE, GREY, ROUND, STRUT, WATER, page, says, tint, words
from _t3_04 import glass

from chb.figlib import figure


@figure("t3-04-three-views-dissolving", size=(5.3, 2.8), kind="three-views",
     alt="Three panels. First a glass with a small cube and a dashed line where the cube once ended. Second a block of six-sided sugar molecules, small bent water molecules that pull at its edge with dotted lines, and one sugar molecule that floats free. Third a list: the job is to dissolve, 30 kg go in, 24 kg come back, 6 kg are lost.")
def three(c):
    page(c, 5.3, 2.8)
    for x, t in ((2.2, "what you see"), (6.75, "what the molecules do"), (11.25, "what the account says")):
        words(c, x, 6.75, t)
    for x in (4.35, 9.1):
        c.segment((x, 0.6), (x, 6.9), color="light", width=0.8)
    glass(c, 2.2, 1.2, 2.8, 4.6, 0.78, pale=0.82)
    c.path([(1.6, 1.25), (1.6, 2.45), (2.8, 2.45), (2.8, 1.25)], color=GREY, width=0.9, dash="dashed")
    c.polygon([(1.85, 1.23), (2.55, 1.23), (2.55, 1.93), (1.85, 1.93)], fill="white", color="ink", width=1.0)

    def sugar(x, y, r=0.34):
        c.polygon([(x + r * math.cos(math.radians(60 * i)), y + r * math.sin(math.radians(60 * i))) for i in range(6)], fill=tint(GONE, 0.6), color=GONE, width=1.0)

    def water(x, y, turn):
        for s in (-1, 1):
            a = math.radians(turn + 52 * s)
            c.circle((x + 0.17 * math.cos(a), y + 0.17 * math.sin(a)), 0.075, fill="white", color="ink", width=0.6)
        c.circle((x, y), 0.13, fill=tint(WATER, 0.35), color=WATER, width=0.7)

    for i in range(5):
        for k in range(2):
            sugar(5.0 + 0.6 * k, 1.5 + 0.72 * i + 0.36 * k)
    sugar(7.7, 3.3)
    pulls = [(6.45, 2.0, 180), (6.5, 3.0, 170), (6.35, 4.9, 200), (5.3, 5.55, 260), (7.1, 3.95, 320), (7.05, 2.75, 40), (8.3, 3.85, 220), (8.35, 2.8, 150), (7.75, 2.5, 90), (7.7, 4.15, 270)]
    for x, y, t in pulls:
        goal = min([(5.0 + 0.6 * k, 1.5 + 0.72 * i + 0.36 * k) for i in range(5) for k in range(2)] + [(7.7, 3.3)], key=lambda p: math.hypot(p[0] - x, p[1] - y))
        d = math.hypot(goal[0] - x, goal[1] - y)
        u = ((goal[0] - x) / d, (goal[1] - y) / d)
        c.segment((x + 0.2 * u[0], y + 0.2 * u[1]), (goal[0] - 0.34 * u[0], goal[1] - 0.34 * u[1]), color="ink", width=0.9, dash="dotted")
        water(x, y, t)
    for x, y, t in ((8.5, 5.4, 30), (7.2, 5.3, 110), (6.7, 1.2, 60), (8.2, 1.4, 200)):
        water(x, y, t)
    c.text((9.5, 5.6), STRUT + "job", pos="right", color="mutedtext", gap=0)
    c.text((12.9, 5.6), STRUT + "to dissolve", pos="left", gap=0)
    for k, (a, b, ink) in enumerate((("goes in", "30 kg", "ink"), ("comes back", "24 kg", ROUND), ("is lost", "6 kg", GONE))):
        y = 4.6 - 0.75 * k
        c.text((9.5, y), STRUT + a, pos="right", color=ink, gap=0)
        c.text((12.9, y), STRUT + b, pos="left", color=ink, gap=0)
    c.segment((9.5, 2.72), (12.9, 2.72), color=GREY, width=0.7)
    c.text((9.5, 2.35), STRUT + "for 1 kg of product", pos="right", color="mutedtext", gap=0)
    says(c, 13.2, 0.35, "our round numbers")
