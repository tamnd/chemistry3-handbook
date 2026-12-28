import math

from _p8 import GLASS, GREY, STRUT, body, both, page, tint
from _p8_drop import hanging, necking, outline

from chb.figlib import FULL, figure

COLOURS = "real"
RADIUS = 0.737                                   # a tube of 2 mm in capillary lengths of water


def tube(c, x, top, r, high=1.0):
    c.path([(x - r, top), (x + r, top), (x + r, top + high), (x - r, top + high)], closed=True, color=None, fill=tint(GLASS, 0.75))
    for q in (-r, r):
        c.segment((x + q, top), (x + q, top + high), color=GREY, width=1.6)


def cap(b):
    """A small amount of water: the outline from the tip to the place where it first is as wide as the tube."""
    o = outline(b, -1, lambda r, z, p: r >= RADIUS)
    return [(r, z) for r, z, _, _ in o], o[-1][3]


@figure("p8-01-drop-lets-go", size=(FULL, 2.5), kind="drawing",
        alt="Five tubes with water at the end. In the first a flat cap, in the second a half ball, in the third a long full drop. In "
            "the fourth the drop hangs from a thin neck. In the fifth a large drop falls, a small one follows, and a cap stays above.")
def lets_go(c):
    page(c, FULL, 2.5)
    k, top = 1.02, 5.0
    volumes = []
    for n, b in enumerate((1.0, 1.47, 1.39)):
        x = 1.35 + 2.68 * n
        o, v = hanging(b, RADIUS) if n else cap(b)
        volumes.append(v)
        body(c, both(o, x, top - k * o[-1][1], k), width=1.2)
        tube(c, x, top, k * RADIUS)
    assert volumes[0] < volumes[1] < volumes[2]
    r = RADIUS
    neck = necking(r)
    x = 1.35 + 2.68 * 3
    body(c, both(neck, x, top - k * 3.0, k), width=1.2)
    tube(c, x, top, k * r)
    x += 2.68
    left, _ = cap(1.3)
    fallen = [(0.92 * math.sin(math.pi * n / 60), 0.93 - (0.93 + 0.04 * math.cos(2 * math.pi * n / 60)) * math.cos(math.pi * n / 60)) for n in range(61)]
    body(c, both(left, x, top - k * left[-1][1], k), width=1.2)
    tube(c, x, top, k * r)
    c.circle((x, 3.15), 0.13, color="#174F86", width=1.0, fill=tint("#1F6FB8", 0.6))
    body(c, both(fallen, x, 0.95, k), width=1.2)
    for n, words in enumerate(("at rest", "at rest", "at rest", "the neck", "the fall")):
        c.text((1.35 + 2.68 * n, 0.4), STRUT + words)
