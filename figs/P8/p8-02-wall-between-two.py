import math

from _p8 import EDGE, GREY, REPEL, STRUT, WATER, page, tint
from _p8_curve import FILM, arc

from chb.figlib import BACK, FULL, MARK, figure

COLOURS = "real"

# three films meet at 120°: with radii 1 and 2 cm the middles are sqrt(3) cm apart and the wall has 2 cm
D = math.sqrt(1 + 4 - 2 * 1 * 2 * math.cos(math.radians(60)))
RX = (D * D + 1 - 4) / (2 * D)
RY = math.sqrt(1 - RX * RX)
WALL = 1 / (1 / 1 - 1 / 2)
WX = RX - math.sqrt(WALL ** 2 - RY ** 2)
assert abs(WALL - 2) < 1e-12 and round(4 * FILM / 0.01) == 10 and round(4 * FILM / 0.02) == 5


def turn(ax, ay):
    """Direction of the film at the ring as an angle, from the middle of its ball."""
    return math.degrees(math.atan2(ay, ax))


@figure("p8-02-wall-between-two", size=(FULL, 3.0), kind="drawing",
        alt="Two soap bubbles that touch, cut through the middle. The left one has a radius of 1 centimetre and 10 pascals, the right "
            "one 2 centimetres and 5 pascals. The wall between them is an arc with a radius of 2 centimetres that bends into the "
            "right one. At the upper corner the three films meet at 120 degrees.")
def wall(c):
    page(c, FULL, 3.0)
    s, x, y = 1.6, 4.9, 3.75
    q = lambda p: (x + s * p[0], y + s * p[1])  # noqa: E731
    a = turn(RX, RY)
    small = [q(p) for p in arc(0, 0, 1, a, 360 - a)]
    b = turn(RX - D, RY)
    large = [q(p) for p in arc(D, 0, 2, b, -b)]
    w = turn(RX - WX, RY)
    mid = [q(p) for p in arc(WX, 0, 2, -w, w)]
    c.path([*small, *mid], closed=True, color=None, fill=tint(REPEL, 0.8), layer=BACK)
    c.path([*large, *mid], closed=True, color=None, fill=tint(WATER, 0.87), layer=BACK)
    for line in (small, large, mid):
        c.path(line, color=EDGE, width=2.6)
    c.text(q((-0.35, 0)), "10 Pa")
    c.text(q((D + 0.3, 0)), "5 Pa")
    c.text(q((-0.35, -0.38)), STRUT + r"$r = 1$ cm", color=GREY)
    c.text(q((D + 0.3, -0.38)), STRUT + r"$r = 2$ cm", color=GREY)
    ring = q((RX, RY))
    # the three films leave the ring at 120°
    c.circle(ring, 0.42, color=REPEL, width=0.9, layer=MARK)
    c.segment((ring[0] - 0.3, ring[1] + 0.3), (3.3, 6.5), color="muted", width=0.5)
    c.text((3.3, 6.5), STRUT + "120° between the films", pos="above", gap=1)
    m = q((WX + 2 * math.cos(0.32), 2 * math.sin(0.32)))
    c.segment(m, q((0.75, 1.05)), color="muted", width=0.5)
    c.text(q((0.75, 1.05)), STRUT + "wall, radius 2 cm, holds 5 Pa", pos="right", gap=2, size="small")
