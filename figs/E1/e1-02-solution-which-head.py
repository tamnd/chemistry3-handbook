"""E1, Chapter 2, fig:hai-solution-which-head. A minus head and a plus head find each other: a pair without a charge, and nothing left for the hair."""

from _e1 import page, surfactant, water
from _e1_02 import STRUT, ground

from chb.figlib import FULL, figure


@figure("e1-02-solution-which-head", size=(FULL, 1.9), kind="particles",
        alt="Three pictures. First: a molecule with a minus head and one with a plus head swim towards each other. Second: the heads lie side by side, and the tails too. "
            "Third: six such pairs lie as a solid clump in the water, and the hair below is bare.")
def which_head(c):
    page(c, FULL, 1.9)
    W = 4.2
    for k, words in enumerate(("minus and plus", "a pair, with no charge left", "clumps, and a bare hair")):
        x = 0.1 + (W + 0.36) * k
        water(c, x, 0.75, x + W, 4.7, skin=False)
        if k == 0:
            surfactant(c, (x + 1.35, 2.0), 125, charge=-1, length=1.3, r=0.19, bend=6)
            surfactant(c, (x + 2.85, 2.0), 55, charge=1, length=1.3, r=0.19, bend=6)
            c.arrow((x + 1.6, 1.5), (x + 1.98, 1.5), color="ink", width=1.3)
            c.arrow((x + 2.6, 1.5), (x + 2.22, 1.5), color="ink", width=1.3)
        elif k == 1:
            for s, q in ((-1, -1), (1, 1)):
                surfactant(c, (x + 2.1 + 0.19 * s, 1.9), 90, charge=q, length=1.5, r=0.19, bend=5)
        else:
            ground(c, x, x + W, 0.8, 1.2, step=1.05, lift=0.08, plate=0.08)
            for j in range(12):
                up = j % 4 < 2
                surfactant(c, (x + 0.72 + 0.25 * j, 2.05 if up else 3.85), 90 if up else -90, charge=1 if j % 2 else -1, length=1.35, r=0.13, bend=4)
        c.text((x + W / 2, 0.35), STRUT + words)
