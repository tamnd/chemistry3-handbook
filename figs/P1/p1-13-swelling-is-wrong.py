"""P1, Chapter 13, fig:gas-swelling-is-wrong. The same air cold and hot: only the arrows grow."""

import math

from _p1_13 import PUSH

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import particles

SIZE, N = 0.3, 10
W, HIGH = 13.0, 7.0
BODY = [(SIZE / 0.5 * particles.radius(e), SIZE / 0.5 * x, SIZE / 0.5 * y) for e, x, y in particles.shape("N2")]
PLACES = particles.scatter([BODY] * N, (1, 1, W - 1, HIGH - 1), 39, 0.6)


@figure("p1-13-swelling-is-wrong", size=(FULL, 2.4), kind="particles",
        alt="Two closed boxes of one size with the same ten nitrogen molecules at the same places, at 150 and at 600 "
            "kelvin. The molecules have one size in both boxes. The arrows of the hot molecules are twice as long.")
def swelling_is_wrong(c):
    # directions and lengths that look random, and keep each arrow in the box and off the other molecules
    rnd = [(97 * i * i + 61 * i + 119 * (37 + 11 * i)) % 360 for i in range(N)]
    long = [0.8 + 0.5 * ((37 * i) % N) / N for i in range(N)]
    for x, T, k in ((0, 150, 1), (W + 2.5, 600, 2)):
        ch.box(c, x, 0, x + W, HIGH)
        c.text((x + W / 2, HIGH + 0.75), f"{T} K")
        for (a, b, turn), way, s in zip(PLACES, rnd, long, strict=True):
            u, v = math.cos(math.radians(way)), math.sin(math.radians(way))
            ch.molecule(c, (x + a, b), "N2", r=SIZE, turn=turn)
            c.arrow((x + a, b), (x + a + k * s * u, b + k * s * v), color=PUSH, width=1.3)
    ch.not_to_scale(c, (W + 1.25, -1.0))
