"""Q1, Chapter 2, fig:box-string-to-equation. One half wave and three on the same string, and the circles that fit the hills."""

from _q1_02 import FULL, GREY, INK, KINETIC, PLUS, math, page, text

from chb.figlib import figure

H = 2.3


@figure("q1-02-string-to-equation", size=(FULL, H), kind="drawing",
        alt="Two strings between two posts. The left one has one half wave, and a large circle fits its hill. The right one has three half waves of the same height, and the circle at "
            "a hill has one ninth of the radius.")
def strings(c):
    page(c, FULL, H)
    length, high = 5.2, 0.8
    base = 3.6
    for x0, j, words in ((0.75, 1, "one half wave"), (7.45, 3, "three half waves")):
        for x in (x0, x0 + length):
            c.segment((x, base - 0.9), (x, base + 0.9), color=GREY, width=2.2)
        c.segment((x0, base), (x0 + length, base), color=GREY, width=0.5, dash="dashed")
        r = 1 / (high * (j * math.pi / length) ** 2)
        x = x0 + length / 2 / j
        y = base + high - r
        reach = 47 if j == 1 else 180                         # degrees to each side of the top: only a piece of the large circle
        c.path([(x + r * math.sin(math.radians(t)), y + r * math.cos(math.radians(t))) for t in range(-reach, reach + 1)], color=KINETIC, width=1.0)
        a = math.radians(90 - 47) if j == 1 else math.radians(20)
        c.circle((x, y), 0.045, n=30, color=KINETIC, fill=KINETIC)
        c.arrow((x, y), (x + r * math.cos(a), y + r * math.sin(a)), color=KINETIC, width=0.8)
        c.path([(x0 + length * i / 200, base + high * math.sin(j * math.pi * i / 200)) for i in range(201)], color=PLUS, width=2.2)
        text(c, x0 + length / 2, 5.4, words, INK)
        if j == 1:
            c.segment((x, y), (x - r * math.cos(a), y + r * math.sin(a)), color=KINETIC, width=0.6)
            text(c, x + 0.25, y + 0.05, "radius 9", KINETIC, "right", gap=1)
        else:
            text(c, x, y - 1.75, "radius 1", KINETIC)
            c.segment((x, y - 1.5), (x, y - 0.1), color=KINETIC, width=0.4)
