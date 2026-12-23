"""E1, Chapter 1, fig:soa-dish-hand-cloth. The same drop with its coat above a plate, above skin and above the threads of a cloth."""

import math

from _e1 import page, surfactant, water
from _e1_01 import FAT, FILL, SKIN, SOLID, STRUT, tint
from _e1_tails import coat

from chb.figlib import FULL, figure


@figure("e1-01-dish-hand-cloth", size=(FULL, 2.2), kind="drawing",
        alt="Three pictures of water over a ground: a flat plate, uneven skin, and a cloth of round threads. In each one some fat is still on the ground "
            "with soap at its edge, and above it floats the same round drop of fat with its coat of soap.")
def dish_hand_cloth(c):
    page(c, FULL, 2.2)
    for k, words in enumerate(("a plate", "a hand", "a cloth")):
        x = 2.13 + 4.6 * k
        x0, x1 = x - 2.05, x + 2.05
        water(c, x0, 0.8, x1, 5.4, skin=False)

        def top(u, k=k):
            return 1.5 + (0.13 * math.cos(2.6 * u) + 0.06 * math.cos(7.1 * u + 1) if k == 1 else 0)

        xs = [-2.05 + 4.1 * j / 60 for j in range(61)]
        spot = [u for u in xs if -1.75 <= u <= -0.35]
        if k < 2:
            colour = SOLID if k == 0 else SKIN
            c.path([(x0, 0.8)] + [(x + u, top(u)) for u in xs] + [(x1, 0.8)], closed=True, color=colour, width=0.8, fill=tint(colour, 0.8 if k == 0 else 0.45), layer=FILL)
        else:
            for row, y in enumerate((1.02, 1.3)):
                for j in range(9 - row):
                    c.circle((x0 + 0.25 + 0.45 * j + 0.225 * row, y), 0.215, color=SOLID, width=0.8, fill=tint(SOLID, 0.8), layer=FILL)
        c.path([(x + u, top(u)) for u in spot] + [(x + u, top(u) + 0.36 * math.sin(math.pi * (u + 1.75) / 1.4) ** 0.5) for u in reversed(spot[1:-1])], closed=True,
               color=FAT, width=0.8, fill=tint(FAT, 0.72), layer=FILL)
        for u in (-1.45, -1.05, -0.65):
            surfactant(c, (x + u, top(u) + 0.42), 270, length=0.28, r=0.13)
        coat(c, (x + 0.55, 3.75), 0.72, 12, length=0.42, r=0.13, bend=12)
        c.arrow((x - 0.45, 2.35), (x - 0.12, 2.8), color="muted", width=1.0)
        surfactant(c, (x + 1.1, 2.1), 160, length=0.55, r=0.13, bend=25)
        c.text((x, 0.35), STRUT + words)
