"""M3, Chapter 9, fig:lum-lean. A wave goes through a slab, and the electrons of the slab lean with it."""

import math

from _m3_09 import BACK, ELECTRON, FILL, MAIN, MARK, WARM, page, tint, words

from chb.figlib import FULL, figure

H = 2.55
COLOURS = "real"
N, WAVE, X0, X1 = 1.5, 1.8, 4.3, 8.98                       # the index, the wave outside in cm, the slab
LATE = (N - 1) * (X1 - X0) / WAVE
assert round(LATE, 2) == 1.3


def way(x):
    """The place in the wave, in turns, at the time of the drawing."""
    return (min(x, X0) + N * (min(max(x, X0), X1) - X0) + max(x - X1, 0) - 0.55) / WAVE


@figure("m3-09-electrons-lean-with-light", size=(FULL, H), kind="drawing",
        alt="A wave comes from the left, goes through a slab and leaves it on the right. In the slab its crests stand closer together, two thirds of the distance outside. The atoms in the "
            "slab are drawn as a dark dot with a cloud, and each cloud is shifted up or down, as the wave is at this place. Behind the slab a dashed wave shows where the light would be without the slab.")
def lean(c):
    page(c, FULL, H)
    mid, high = 3.45, 0.75
    c.polygon([(X0, 1.55), (X1, 1.55), (X1, 5.55), (X0, 5.55)], color="#5B8FA3", width=1.0, fill=tint("#5B8FA3", 0.86), layer=BACK)
    xs = [0.3 + 0.03 * i for i in range(430)]
    c.path([(x, mid + high * math.sin(2 * math.pi * way(x))) for x in xs if x <= 12.95], color=WARM, width=2.0, layer=MAIN)
    c.path([(x, mid + high * math.sin(2 * math.pi * (x - 0.55) / WAVE)) for x in xs if X1 <= x <= 12.95], color="muted", width=1.1, dash="dashed", layer=BACK)
    c.path([(12.75, 5.2), (13.3, 5.2)], color=WARM, width=1.6, arrow="->")
    for i in range(8):
        x = X0 + 0.34 + i * (X1 - X0 - 0.68) / 7
        s = math.sin(2 * math.pi * way(x))
        for y in (5.12, 1.98):
            c.circle((x, y + 0.14 * s), 0.24, color=ELECTRON, width=0.8, fill=tint(ELECTRON, 0.72), layer=FILL)
            c.circle((x, y), 0.06, color="ink", width=0.5, fill="ink", layer=MARK)
    top = [x for x in xs if abs((way(x) - 0.25) % 1) < 0.01 or abs((way(x) - 0.25) % 1 - 1) < 0.01]
    a = 0.55 + WAVE * 0.25
    c.path([(a, 4.35), (a + WAVE, 4.35)], color="ink", width=0.8, arrow="<->")
    words(c, a + WAVE / 2, 4.65, r"$\lambda$")
    first = next(x for x in top if x > X0 + 1.2)
    c.path([(first, 4.35), (first + WAVE / N, 4.35)], color="ink", width=0.8, arrow="<->", layer=MARK)
    c.text((first + WAVE / N + 0.1, 4.45), r"$\lambda/n$", pos="right", gap=0)
    words(c, 2.2, 1.1, "empty space")
    words(c, (X0 + X1) / 2, 1.1, "the slab: each cloud leans with the light")
    words(c, 11.3, 1.1, "empty space again")
    c.segment((9.4, 0.45), (10.1, 0.45), color="muted", width=1.1, dash="dashed")
    words(c, 10.2, 0.45, "without the slab", pos="right", gap=0)
