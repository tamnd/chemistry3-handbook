"""E1, Chapter 1, fig:soa-three-steps. A film of fat on a plate, the same fat rolled up, and the same fat as a drop with a coat of soap."""

import math

from _e1 import dots, page, solid, surfactant, water
from _e1_01 import FAT, FILL, STRUT, polar, tint
from _e1_tails import coat

from chb.figlib import FULL, figure

AREA = 1.5                                   # cm², the cut through the fat, equal in the three pictures
THICK = 0.46
ROLL = 128                                   # the angle at the foot of the rolled fat, in degrees
LONG, R = 0.4, 0.13


def cap(x, y, area, angle):
    """The outline of a drop that sits on the line at the height y, with the angle at its foot, its radius and its middle."""
    a = math.radians(angle)
    r = math.sqrt(area / (a - math.sin(a) * math.cos(a)))
    p = (x, y - r * math.cos(a))
    return [polar(p, 90 - angle + 2 * angle * k / 80, r) for k in range(81)], r, p


def area(pts):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2


@figure("e1-01-three-steps-off-the-plate", size=(FULL, 2.2), kind="drawing",
        alt="Three pictures of a cut through a plate under water. Left: a flat film of fat on the plate, with soap at its edge, heads in the water and "
            "tails in the fat. Middle: the same fat has rolled up to a round bead that holds the plate only with a small foot. Right: the fat is a round "
            "drop in the water with a full coat of soap, and the plate is clean.")
def three_steps(c):
    page(c, FULL, 2.2)
    ground = 1.35
    for k, words in enumerate(("a film", "it rolls up", "a drop in its coat")):
        x = 2.13 + 4.6 * k
        x0, x1 = x - 2.05, x + 2.05
        water(c, x0, ground, x1, 5.4, skin=False)
        solid(c, x0, 0.8, x1, ground, STRUT + "plate")
        c.text((x, 0.35), STRUT + words)
        if k == 0:
            w = AREA / THICK
            film = [(x - w / 2, ground), (x + w / 2, ground), (x + w / 2, ground + THICK), (x - w / 2, ground + THICK)]
            assert math.isclose(area(film), AREA)
            c.path(film, closed=True, color=FAT, width=0.8, fill=tint(FAT, 0.72), layer=FILL)
            for q in dots(lambda a, b: True, x - w / 2 + 0.12, ground + 0.1, x + w / 2 - 0.08, ground + THICK - 0.06):
                c.circle(q, 0.018, color=FAT, fill=FAT, width=0.2, layer=FILL)
            for dx in (-1.35, -0.75, -0.1, 0.55, 1.2):
                surfactant(c, (x + dx, ground + THICK + 0.08), 270 + 14 * dx, length=0.34, r=R)
            for dx, y, a in ((-1.2, 3.0, 285), (0.2, 3.5, 255), (1.35, 3.1, 240), (-0.7, 4.5, 20), (0.95, 4.7, 310)):
                surfactant(c, (x + dx, y), a, length=0.55, r=R, bend=25)
        elif k == 1:
            pts, r, p = cap(x, ground, AREA, ROLL)
            assert abs(area(pts) - AREA) < 0.01
            c.path(pts, closed=True, color=FAT, width=0.8, fill=tint(FAT, 0.72), layer=FILL)
            for q in dots(lambda a, b: math.dist((a, b), p) < r - 0.09 and b > ground + 0.07, x - r, ground, x + r, p[1] + r):
                c.circle(q, 0.018, color=FAT, fill=FAT, width=0.2, layer=FILL)
            for j in range(9):
                a = 90 - 108 + 216 * j / 8
                surfactant(c, polar(p, a, r + 0.6 * R), a + 180, length=LONG, r=R, bend=12)
            for dx, y, a in ((-1.4, 4.6, -10), (1.3, 4.6, 200)):
                surfactant(c, (x + dx, y), a, length=0.55, r=R, bend=25)
        else:
            r = math.sqrt(AREA / math.pi)
            coat(c, (x, 3.7), r, 12, length=LONG, r=R, bend=12)
            c.arrow((x, 1.75), (x, 2.55), color="muted", width=1.0)
            surfactant(c, (x - 1.6, 2.2), 60, length=0.55, r=R, bend=25)
