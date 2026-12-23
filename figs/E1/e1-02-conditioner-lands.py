"""E1, Chapter 2, fig:hai-lands. Three steps of a conditioner: in the water, the first ones on the hair, a coat of tails."""

from _e1 import MINUS, page, sign, surfactant, water
from _e1_02 import STRUT, ground
from _e1_tails import ball, on_solid

from chb.figlib import FULL, figure

W = 4.2


@figure("e1-02-conditioner-lands", size=(FULL, 2.1), kind="particles",
        alt="Three pictures of the surface of a hair with minus signs. First: molecules with a plus head swim in the water, some as a ball. Second: three of them "
            "sit on the hair with the head down. Third: they stand side by side, and above the hair is a coat of tails.")
def lands(c):
    page(c, FULL, 2.1)
    for k, words in enumerate(("in the water", "the first ones land", "a coat of tails")):
        x = 0.1 + (W + 0.36) * k
        water(c, x, 0.75, x + W, 5.2, skin=False)
        ground(c, x, x + W, 0.8, 1.5, step=1.05, lift=0.1, plate=0.06)
        for j in range(8):                              # the minus groups of the hair
            q = (x + 0.27 + 0.522 * j, 1.27)
            c.circle(q, 0.13, color="white", width=0.5, fill=MINUS)
            sign(c, q, 0.07, -1)
        if k == 0:
            ball(c, (x + 1.45, 3.7), 10, charge=1, length=0.62, r=0.14, core=0.1, bend=14)
            for p, a in (((3.3, 2.5), 60), ((3.45, 4.6), 200), ((0.75, 2.15), 20)):
                surfactant(c, (x + p[0], p[1]), a, charge=1, length=0.85, r=0.14, bend=12)
        elif k == 1:
            for u, a in ((0.55, 76), (1.6, 100), (3.4, 84)):
                surfactant(c, (x + u, 1.73), a, charge=1, length=0.85, r=0.14, bend=12)
            for p, a in (((2.55, 2.4), 70), ((1.0, 4.2), 330), ((3.1, 4.1), 100)):
                surfactant(c, (x + p[0], p[1]), a, charge=1, length=0.85, r=0.14, bend=12)
        else:
            on_solid(c, x + 0.05, x + W - 0.05, 1.6, 12, length=0.85, r=0.14, bend=8)
            c.arrow((x + 0.7, 3.65), (x + 3.5, 3.65), color="#0284C7", width=1.6)
            c.text((x + W / 2, 4.25), STRUT + "water glides over it", color="#0369A1")
        c.text((x + W / 2, 0.35), STRUT + words)
