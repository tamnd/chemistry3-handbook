"""E1, Chapter 2, fig:hai-fat-leaves. A film of fat on a hair rolls up between the heads of the surfactant and floats off."""

import math

from _e1 import FAT, page, polar, surfactant, water
from _e1_02 import FILL, STRUT, ground, tint
from _e1_tails import coat

from chb.figlib import FULL, figure


def cap(c, x, y, half, high):
    """Fat that lies on the hair: a hill with a flat foot. Gives its outline from left to right."""
    r = (half * half + high * high) / (2 * high)
    m = (x, y + high - r)
    a = math.degrees(math.asin(half / r)) if high <= r else 180 - math.degrees(math.asin(half / r))
    pts = [polar(m, 90 + a - 2 * a * k / 40, r) for k in range(41)]
    c.path(pts, closed=True, color=FAT, width=0.9, fill=tint(FAT, 0.6), layer=FILL)
    return m, r, a


@figure("e1-02-fat-leaves-a-hair", size=(FULL, 1.95), kind="drawing",
        alt="Three pictures of the surface of a hair in water. In the first a flat film of fat lies on the scales. In the second soap molecules with their tails "
            "in the fat stand round it, and the film has drawn together to a hill. In the third a round drop with its coat of heads floats above the free scales.")
def fat_leaves(c):
    page(c, FULL, 1.95)
    w = 4.2
    for k, words in enumerate(("fat on the scales", "it draws together", "it floats off")):
        x = 0.15 + 4.5 * k
        water(c, x, 0.7, x + w, 4.7, skin=False)
        ground(c, x, x + w, 0.75, 1.45, step=0.6, lift=0.12, plate=0.12)
        c.text((x + w / 2, 0.35), STRUT + words)
        if k == 0:
            cap(c, x + 2.1, 1.5, 1.6, 0.42)
            for q, a in (((x + 0.75, 3.5), 200), ((x + 2.3, 3.1), 300), ((x + 3.4, 3.8), 80)):
                surfactant(c, q, a, length=0.6, r=0.14, bend=15)
        elif k == 1:
            m, r, a = cap(c, x + 2.1, 1.5, 0.95, 1.05)
            for j in range(9):
                t = 90 + (a - 12) - 2 * (a - 12) * j / 8
                surfactant(c, polar(m, t, r + 0.08), t + 180, length=0.45, r=0.13, bend=10 * (-1) ** j)
            surfactant(c, (x + 0.6, 3.7), 240, length=0.6, r=0.14, bend=15)
        else:
            coat(c, (x + 2.1, 3.4), 0.62, 11, length=0.42, r=0.13, bend=12)
            c.arrow((x + 3.35, 2.9), (x + 3.35, 4.1), color="muted", width=1.1)
