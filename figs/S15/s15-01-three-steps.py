"""S15, Chapter 1, fig:gra-three-steps. Count a few, weigh them, weigh all, divide."""

from _s15 import COUNTS, MARK, STRUT, bag, box, page, pocket_scale
from _s15_01 import RICE, grain, heap

from chb.figlib import FULL, figure

assert round(1000 / (2.0 / 100)) == 50_000


@figure("s15-01-three-steps", size=(FULL, 2.6), kind="drawing",
        alt="Three pictures from left to right. One: 100 grains in ten rows of ten. Two: these grains on a scale that shows 2.0 g. Three: the whole bag on a "
            "scale that shows 1000 g. Below them a box: 1000 g divided by 0.020 g is 50,000 grains.")
def steps(c):
    page(c, FULL, 2.6)
    for x, k, words in ((2.0, 1, "count a few"), (6.7, 2, "weigh them"), (11.4, 3, "weigh all")):
        c.circle((x - 1.35, 6.2), 0.24, color=MARK, width=1.0)
        c.text((x - 1.35, 6.2), str(k), color=MARK)
        c.text((x - 1.0, 6.2), STRUT + words, pos="right")
    for i in range(10):
        for j in range(10):
            grain(c, 0.4 + 0.36 * i, 2.45 + 0.3 * j, 12 * ((i * 7 + j * 3) % 5 - 2))
    top = pocket_scale(c, 6.7, 2.3, "2.0 g", 3.0)
    heap(c, 6.7, top, 100, 2.4, seed=3, high=0.7)
    c.text((6.7, 4.55), "one grain: 0.020 g", color="mutedtext")
    top = pocket_scale(c, 11.4, 2.3, "1000 g", 3.0)
    bag(c, 11.4, top, 2.2, 2.5, RICE)
    for x in (4.4, 9.1):
        c.arrow((x - 0.2, 3.6), (x + 0.35, 3.6), color=MARK, width=1.2)
    box(c, 6.7, 0.95, 9.6, 1.2, r"\text{number} = \frac{1000\ \text{g}}{0.020\ \text{g}} = 50{,}000\ \text{grains}", colour=COUNTS, strong=True, math_label=True)
