"""E1, Chapter 8, fig:lau-softener. Softener in the main wash finds the surfactant of the powder; in the last rinse it finds the fibre."""

from _e1 import page, solid, surfactant, water
from _e1_08 import STRUT
from _e1_tails import on_solid

from chb.figlib import FULL, figure

PAIRS = 6


@figure("e1-08-minus-meets-plus", size=(FULL, 2.45), kind="particles",
        alt="Left, the main wash: six softener molecules with plus heads and six surfactant molecules with minus heads stand in pairs, head beside head. "
            "Right, the last rinse: six softener molecules sit on a cotton fibre, heads down and tails up.")
def softener(c):
    page(c, FULL, 2.45)
    for x0, head, foot in ((0.1, "in the main wash", "six pairs, and nothing is left"), (6.9, "in the last rinse", "the softener lies on the cloth")):
        water(c, x0, 0.75, x0 + 6.45, 5.55, skin=False)
        c.text((x0 + 3.22, 5.88), STRUT + head)
        c.text((x0 + 3.22, 0.35), STRUT + foot)
    for k in range(PAIRS):
        x, y = 0.75 + 2.1 * (k % 3), 4.75 - 1.95 * (k // 3) - 0.35 * (k % 3 == 1)
        for s, q in ((0, -1), (1, 1)):
            surfactant(c, (x + 0.42 * s, y), 275 if s == 0 else 265, q, 1.2, 0.2, bend=8)
    solid(c, 6.9, 0.75, 13.35, 1.75, "cotton")
    on_solid(c, 7.1, 13.15, 1.75, PAIRS, 1, length=1.25, r=0.2, bend=22)
    c.text((10.1, 4.6), STRUT + "the minus of the powder has gone", color="mutedtext")
    c.text((10.1, 4.18), STRUT + "with the water of the wash", color="mutedtext")
