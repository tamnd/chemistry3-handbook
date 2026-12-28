"""P8, Preface, fig:p8-one-idea. One idea, four times: a drop, a gas on a solid, soap in water, two grains with and without a coat."""

import math

from _p8_12 import EDGE, WATER, arrow, grain, hairs, page, tint, words
from _p8_ball import cut, pool, soap
from _p8_seats import SOLID, ball, solid

from chb.figlib import FULL, figure

BLUE = "#1D4ED8"
R = 0.42


@figure("p8-00-one-idea", size=(FULL, 2.7), kind="map",
        alt="Four pairs with an arrow between left and right. Eight small drops become one round drop of the same volume. A solid with "
            "empty seats gets a molecule on each seat. Single soap molecules in water gather in a ball with the tails inside. In the "
            "last pair two bare grains pull at each other and stick, and two grains with a coat of chains stay apart.")
def views(c):
    page(c, FULL, 2.7)
    for x in (0.1, 6.83):
        for y in (0.1, 3.53):
            c.rounded_rect(x, y, x + 6.53, y + 3.25, 0.14, color="light", width=1.0)
    # eight drops and one: the volume is the same, so the large one is twice as wide
    for k in range(8):
        a = 2 * math.pi * k / 7
        p = (1.55, 5.5) if k == 7 else (1.55 + 0.82 * math.cos(a), 5.5 + 0.82 * math.sin(a))
        c.circle(p, R / 1.35, color=EDGE, width=1.2, fill=tint(WATER, 0.7))
    c.circle((5.1, 5.5), 2 * R / 1.35, color=EDGE, width=1.4, fill=tint(WATER, 0.7))
    # empty seats and full seats
    solid(c, 7.1, 9.5, 5.2, 5, r=0.2, depth=0.75)
    for m in solid(c, 10.7, 13.1, 5.2, 5, r=0.2, depth=0.75):
        ball(c, *m, 0.2)
    for x, y in ((7.45, 6.35), (8.05, 5.95), (8.5, 6.4), (9.2, 6.1), (8.75, 5.85)):
        ball(c, x, y, 0.2, sits=False)
    # single soaps and a ball of them
    pool(c, 0.35, 0.95, 2.95, 3.1, skin=False)
    pool(c, 3.75, 0.95, 6.35, 3.1, skin=False)
    for x, y, a in ((0.6, 1.3, 25), (1.75, 1.2, 40), (0.65, 2.75, -20), (1.8, 2.9, -30), (0.75, 1.95, 5), (2.7, 2.45, 200), (2.75, 1.75, 215)):
        soap(c, (x, y), a, length=0.62, r=0.12, bend=12)
    cut(c, (5.05, 2.02), 12, length=0.6, r=0.12)
    # two grains without and with a coat
    for x in (7.55, 9.0):
        grain(c, x, 2.1, 0.42)
    arrow(c, (8.02, 2.1), (8.24, 2.1), BLUE)
    arrow(c, (8.53, 2.1), (8.31, 2.1), BLUE)
    for k, x in enumerate((11.05, 12.55)):
        hairs(c, x, 2.1, 0.42, 16, 0.3, seed=3 + k)
        grain(c, x, 2.1, 0.42)
    for x, y in ((3.33, 5.5), (10.1, 5.5), (3.35, 2.02)):
        arrow(c, (x - 0.24, y), (x + 0.24, y), width=1.8)
    for x, y, t in ((1.55, 3.95, "eight drops"), (5.1, 3.95, "one drop"), (8.3, 3.95, "bare seats"), (11.9, 3.95, "seats with a gas"),
                    (1.65, 0.5, "tails in water"), (5.05, 0.5, "tails inside a ball"), (8.28, 0.5, "bare grains stick"), (11.8, 0.5, "coats hold them off")):
        words(c, x, y, t)
