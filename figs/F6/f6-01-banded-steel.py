"""F6, Chapter 1, fig:fcm-banded. The bands of wootz steel for the eye and under the microscope. A drawing, after no photograph."""

import math

from _f6_01 import FULL, GREY, SOURCE, STONE, figure, page, random, say, tint


@figure("f6-01-banded-steel", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Left a blade with wavy light and dark bands along it, and a small ring on it. Right the inside of the ring, much larger: rows of light round grains lie in a dark ground of fine layers.")
def banded(c):
    page(c, FULL, 2.3)
    top = lambda x: 3.95 - 0.02 * (x - 0.3) ** 2 * (x > 0.3)
    low = lambda x: 2.35 + 0.045 * (x - 0.3) ** 2 * (x > 0.3)
    end = 5.25
    xs = [0.3 + (end - 0.3) * k / 80 for k in range(81)]
    rim = [(x, top(x)) for x in xs] + [(x, min(low(x), top(x))) for x in reversed(xs)]
    c.polygon(rim, color="ink", fill="#6B7280", width=1.2)
    for n in range(9):
        pts = []
        for x in xs:
            a, b = min(low(x), top(x)), top(x)
            v = a + (b - a) * (n + 0.8) / 9.6 + 0.07 * math.sin(3.1 * x + 0.9 * n) * (b - a) / 1.6
            pts.append((x, v))
        c.path(pts, color="#E5E7EB", width=1.7)
    c.circle((3.3, 3.25), 0.3, color=SOURCE, width=1.8)
    x, y, r = 9.4, 3.1, 2.45
    for v in (-0.3, 0.3):
        c.path([(3.3, 3.25 + v), (x - 0.15, y + (r if v > 0 else -r))], color=SOURCE, width=0.8, dash="dashed")
    c.circle((x, y), r, color=SOURCE, fill="#5B6472", width=1.8)
    for k in range(-15, 16):
        d = 0.155 * k
        half = math.sqrt(max(r * r - d * d, 0)) - 0.06
        c.path([(x - half, y + d), (x + half, y + d)], color="#7F8896", width=0.6)
    rnd = random.Random(9)
    for row in range(5):
        for k in range(17):
            u = -2.3 + 0.29 * k + 0.1 * rnd.random()
            v = 1.62 - 0.82 * row + 0.16 * math.sin(1.4 * u + row) + 0.16 * (rnd.random() - 0.5)
            q = 0.09 + 0.05 * rnd.random()
            if math.hypot(u, v) < r - 0.2:
                c.circle((x + u, y + v), q, n=14, color="ink", fill="#F3F4F6", width=0.5)
    say(c, 2.8, 1.1, "for the eye: waves of light and dark")
    say(c, x, 0.25, "under the microscope")
    c.path([(x + 1.55, y + 1.4), (12.05, 5.0)], color=GREY, width=0.8)
    say(c, 11.75, 5.6, ["iron carbide", "in grains"], pos="right")
