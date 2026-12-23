"""S2, Chapter 6, fig:dew-can-and-air. Cold and warm cups, red and blue. The moving figure is interactive/can-and-air."""

from _s2 import CM, TABLE, Art, floor, ground, page
from _s2_06 import BLUE, BLUE_LINE, COOL, RED, RED_LINE, WARM, cup
from _s2_can import ring

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-can-and-air", size=(FULL, 2.0), kind="drawing",
        alt=("Four clear plastic cups in a row. One is cold with a red drink, and clear drops are on its outside. Two is cold with a blue "
             "drink, and clear drops are on its outside. Three is warm with a red drink, and it is dry. Four is warm with a blue drink, and "
             "it is dry."))
def can_and_air(c):
    page(c, FULL, 2.0)
    width = (CM * FULL - 0.1 - 0.75) / 4
    for k in range(4):
        x, cold = 0.05 + k * (width + 0.25), k < 2
        b = (x, 0.05, x + width, CM * 2.0 - 0.05)
        ground(c, *b, wall=COOL if cold else WARM)
        floor(c, b, 1.55, under=TABLE)
        a = Art(c, (x + width / 2, 1.15), 1.12)
        if cold:
            ring(a, 0.95)
        cup(a, *((BLUE, BLUE_LINE) if k % 2 else (RED, RED_LINE)), wet=0.6 if cold else 0.0, seed=5 + k)
        Art(c).word((x + width / 2, 0.5), "cold" if cold else "warm")
