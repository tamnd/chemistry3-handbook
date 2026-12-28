"""P8, Chapter 10, fig:stl-speckles. Speckles at the start and a little later."""

import math
import random

from _p8_10 import BACK, flicker, grains, page, says, words

from chb.figlib import figure

N = 20


@figure("p8-10-speckles", size=(5.3, 2.35), kind="drawing",
     alt="Four square patterns of bright and dark patches. Two belong to grains of 10 nm: at the start, and 0.3 ms later with a new pattern. Two belong to grains of 1 µm: at the start, and 0.3 ms later with nearly the same pattern.")
def speckles(c):
    page(c, 5.3, 2.35)
    rng = random.Random(77)
    spots = [(rng.uniform(-9, 9), rng.uniform(-9, 9), rng.uniform(0, 2 * math.pi)) for _ in range(70)]
    def bright(shift):
        out = []
        for i in range(N):
            for j in range(N):
                a = [p + s + 2 * math.pi * (x * i + y * j) / (4.2 * N) for (x, y, p), s in zip(spots, shift)]
                out.append((sum(map(math.cos, a)) ** 2 + sum(map(math.sin, a)) ** 2) / len(a))
        return out
    def likeness(a, b):
        ma, mb = sum(a) / len(a), sum(b) / len(b)
        return sum((u - ma) * (v - mb) for u, v in zip(a, b)) / math.sqrt(sum((u - ma) ** 2 for u in a) * sum((v - mb) ** 2 for v in b))
    start = bright([0] * 70)
    later = {}
    for d in (10e-9, 1e-6):
        turned = math.sqrt(2 * 0.3e-3 / flicker(d))
        later[d] = bright([rng.gauss(0, turned) for _ in range(70)])
    assert abs(likeness(start, later[10e-9])) < 0.25 and likeness(start, later[1e-6]) > 0.8
    for k, (pic, name) in enumerate(((start, "start"), (later[10e-9], "0.3 ms later"), (start, "start"), (later[1e-6], "0.3 ms later"))):
        x0 = 0.35 + 3.0 * k + (0.7 if k > 1 else 0)
        w = 2.8 / N
        e = 0.012
        for i in range(N):
            for j in range(N):
                v = 1 - math.exp(-pic[i * N + j] / 1.1)
                c.polygon([(x0 + i * w, 1.3 + j * w), (x0 + (i + 1) * w + e, 1.3 + j * w), (x0 + (i + 1) * w + e, 1.3 + (j + 1) * w + e), (x0 + i * w, 1.3 + (j + 1) * w + e)], fill="#%02x%02x%02x" % (int(45 + 210 * v), int(10 + 200 * v ** 2.2), int(20 + 170 * v ** 2.2)), color=None, width=0, layer=BACK)
        words(c, x0 + 1.4, 0.85, name)
    words(c, 3.25, 4.75, "grains of 10 nm")
    words(c, 9.95, 4.75, "grains of 1 µm")
    c.segment((6.65, 0.9), (6.65, 4.9), color="muted", width=0.7)
    words(c, 6.6, 5.4, "One pattern at the start, and two ways to forget it")
    says(c, 13.2, 0.25, "simulated")
