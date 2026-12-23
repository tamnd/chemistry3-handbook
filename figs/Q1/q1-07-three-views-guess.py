"""Q1, Chapter 7, fig:gue-three-views. A guess as a drawn curve, as a cloud of chances, and as a bar on a line."""

import random

from _q1_07 import BACK, FULL, INK, PLUS, SQUARE, TOTAL, W, bar, energy, frame, math, np, page, text, walls

from chb.figlib import figure

H = 2.5
GUESS = lambda x: math.sin(math.pi * x) + 0.25 * math.sin(2 * math.pi * x) + 0.06 * math.sin(3 * math.pi * x)
E = energy(GUESS)
assert 1.15 < E < 1.25


@figure("q1-07-three-views-guess", size=(FULL, H), kind="three-views",
        alt="Three panels. On squared paper a pencil has drawn a hill that leans to the left. In a box the same guess is a cloud of dots, thickest left of the middle. On the page it is a bar that starts at zero and "
            "reaches over a line, the lowest level.")
def views(c):
    page(c, FULL, H)
    w, y0, y1 = 3.7, 0.95, 4.7
    xs = [0.3, 0.3 + w + 0.85, 0.3 + 2 * (w + 0.85)]
    for x, words, low in zip(xs, ("a hand draws", "the electron", "the page"), ("a curve", "a cloud of chances", "one number")):
        text(c, x + w / 2, 5.4, words, INK)
        text(c, x + w / 2, 0.4, low, INK)
    a = xs[0]
    for i in range(11):
        c.segment((a + i * w / 10, y0), (a + i * w / 10, y0 + w), color="light", width=0.4, layer=BACK)
        c.segment((a, y0 + i * w / 10), (a + w, y0 + i * w / 10), color="light", width=0.4, layer=BACK)
    f = frame(c, (0, 1), (0, 1.3), (a, y0, a + w, y0 + w))
    c.path([f(x, GUESS(x)) for x in np.linspace(0, 0.8, 90)], color=PLUS, width=1.8)
    c.path([f(x, GUESS(x)) for x in np.linspace(0.8, 1, 20)], color=PLUS, width=0.9, dash="dotted")
    tip = f(0.8, GUESS(0.8))
    u, v = np.array([0.55, 0.835]), np.array([-0.835, 0.55])
    c.path([tip, tip + 0.3 * u + 0.1 * v, tip + 1.35 * u + 0.1 * v, tip + 1.35 * u - 0.1 * v, tip + 0.3 * u - 0.1 * v], closed=True, color=INK, width=0.8, fill="#F3D9A4")
    c.path([tip, tip + 0.13 * u + 0.043 * v, tip + 0.13 * u - 0.043 * v], closed=True, color=INK, width=0.6, fill=INK)
    b, r = xs[1], random.Random(7)
    walls(c, b, b + w, y0, y1)
    n = 0
    while n < 420:
        x, y = r.random(), r.gauss(0.5, 0.17)
        if 0.03 < y < 0.97 and 0.015 < x < 0.985 and r.random() * 1.45 < GUESS(x) ** 2:
            c.circle((b + x * w, y0 + y * (y1 - y0)), 0.028, n=10, color=None, fill=SQUARE)
            n += 1
    d = xs[2]
    g = frame(c, (0, 1), (0, 1.5), (d, y0, d + w, y1))
    c.segment(g(0.05, 0), g(0.95, 0), color=INK, width=0.7)
    bar(c, g(0.4, 0)[0], g(0, 0)[1], g(0, E)[1], 0.9, SQUARE)
    c.segment(g(0.05, 1), g(0.95, 1), color=TOTAL, width=1.4)
    text(c, *g(0.79, 1), "$E_1$", TOTAL, "above", gap=3)
    text(c, *g(0.4, E), "$E[\\phi]$", INK, "above", gap=3)
