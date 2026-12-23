"""F6, Chapter 1, fig:fcm-lab-cup. Large and small beans in a cup before and after the shaking. What we expect, not what we saw."""

from _f6_01 import FULL, GREEN, GREY, SOURCE, figure, page, say, tint

from chb.figlib import particles

BIG, SMALL = 0.235, 0.12
SAND = "#A8895B"


def cup(c, x, y, w, h):
    c.path([(x - w / 2 - 0.12, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2 + 0.12, y + h)], color=GREY, width=1.8)


def bean(c, x, y, r):
    colour = GREEN if r > 0.2 else SAND
    c.circle((x, y), r, n=28, color=colour, fill=tint(colour, 0.45), width=0.8)


@figure("f6-01-lab-shake-the-cup", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Left a cup with large and small beans mixed. Middle a close look: a small bean falls into a gap between two large ones. Right the same cup after the shaking, with the small beans below and the "
            "large ones on top.")
def shake(c):
    page(c, FULL, 2.2)
    n, m, wide = 12, 46, 3.0
    mixed = [BIG if k % 5 == 2 else SMALL for k in range(n + m)]
    for x, radii, words in ((2.0, mixed, "before"), (11.4, None, "after the shaking")):
        cup(c, x, 1.0, wide, 3.6)
        a, b = x - wide / 2 + 0.03, x + wide / 2 - 0.03
        if radii:
            for (u, v), r in zip(particles.pour(radii, a, b, 1.03, seed=5)[0], radii, strict=True):
                bean(c, u, v, r)
        else:
            low = [SMALL] * m
            places, _ = particles.pour(low, a, b, 1.03, seed=5)
            top = max(v for _, v in places) + SMALL * 0.6
            for (u, v), r in zip(places, low, strict=True):
                bean(c, u, v, r)
            for (u, v), r in zip(particles.pour([BIG] * n, a, b, top, seed=5)[0], [BIG] * n, strict=True):
                bean(c, u, v, r)
        say(c, x, 0.4, words)
    x, y = 6.7, 2.7
    c.circle((x, y), 1.65, color=SOURCE, fill="white", width=1.4)
    for u, v in ((-0.78, -0.1), (0.72, -0.05), (0.0, -0.95), (-0.35, 0.95)):
        bean(c, x + u, y + v, 0.52)
    bean(c, x + 0.42, y + 0.98, 0.24)
    c.arrow((x + 0.32, y + 0.68), (x + 0.03, y - 0.02), color=SOURCE, width=1.8)
    say(c, x, 0.4, "a small one falls into the gap", color=SOURCE)
    c.arrow((4.0, 2.7), (4.8, 2.7), color=GREY, width=1.4)
    c.arrow((8.6, 2.7), (9.4, 2.7), color=GREY, width=1.4)
