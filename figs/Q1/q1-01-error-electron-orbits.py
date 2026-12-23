"""Q1, Chapter 1, fig:col-error-orbits. The wrong track, which would shine and shrink, and the cloud, which stays."""

import math

from _q1 import GREY, KINETIC, MINUS, SQUARE, STRUT, page
from _q1_01 import cloud, electron, nucleus

from chb.figlib import FULL, figure


def cross_or_tick(c, p, good):
    s = 0.2
    if good:
        c.path([(p[0] - s, p[1]), (p[0] - 0.05, p[1] - s), (p[0] + s * 1.2, p[1] + s)], color="#0F6868", width=2.2)
    else:
        for k in (1, -1):
            c.segment((p[0] - s, p[1] - k * s), (p[0] + s, p[1] + k * s), color=KINETIC, width=2.2)


@figure("q1-01-error-electron-orbits", size=(FULL, 2.4), kind="drawing", aspect="auto",
        alt="Left, crossed out: an electron on a track that winds inward to the nucleus, and a wave of light that leaves it. Right, "
            "with a tick: a round cloud of dots round a nucleus, and no light.")
def orbits(c):
    page(c, FULL, 2.4)
    p, q = (3.0, 3.55), (10.0, 3.55)
    turns = 5
    pts = [((1.75 * (1 - t / 400) ** (1 / 3)) * math.cos(2 * math.pi * turns * t / 400), (1.75 * (1 - t / 400) ** (1 / 3)) * math.sin(2 * math.pi * turns * t / 400)) for t in range(385)]
    c.path([(p[0] + x, p[1] + y) for x, y in pts], color=GREY, width=1.0)
    nucleus(c, p, 0.14)
    electron(c, (p[0] + 1.75, p[1]), 0.15)
    c.path([(5.05 + 1.35 * i / 80, 3.55 + 0.6 * i / 80 + 0.16 * math.sin(2 * math.pi * 4 * i / 80)) for i in range(81)], color=MINUS, width=1.4)
    c.text((5.4, 4.6), "light", pos="above", gap=2, color=MINUS)
    cloud(c, q, 0.6, n=500, seed=6, color=SQUARE)
    nucleus(c, q, 0.09, sign=False)
    for x, word, good in ((3.25, "a track: gone after 16 ps", False), (10.0, "a cloud: it stays", True)):
        c.text((x, 0.75), STRUT + word, pos="center")
        cross_or_tick(c, (x - 2.7, 0.75), good)
