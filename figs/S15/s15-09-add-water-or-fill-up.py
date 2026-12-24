"""S15, Chapter 9, fig:mlr-add-water-or-fill-up. From 20 mL: fill up to 80 mL, or add 80 mL."""

from _s15 import MARK, page
from _s15_09 import tank_dots, words

from chb.figlib import FULL, figure


@figure("s15-09-add-water-or-fill-up", size=(FULL, 2.65), kind="drawing",
        alt="Three glasses with 12 dots each. The first has 20 mL. The second was filled up to 80 mL: the volume is 4 times as large. "
            "The third got 80 mL more: it has 100 mL now, and the volume is 5 times as large.")
def f(c):
    page(c, FULL, 2.65)
    k, y = 0.038, 1.5
    for x, volume, name, lines, seed in ((2.0, 20, "at the start", ["20 mL"], 2), (6.67, 80, "fill up to 80 mL", ["80 mL at the end", "4 times the volume"], 3),
                                         (11.3, 100, "add 80 mL", ["100 mL at the end", "5 times the volume"], 7)):
        tank_dots(c, x, y, 2.7, 4.2, k * volume, 12, seed)
        words(c, x, 6.2, name)
        words(c, x, 1.0, lines)
        if volume > 20:
            c.segment((x - 1.35, y + 20 * k), (x + 1.35, y + 20 * k), color=MARK, width=0.9, dash="dashed")
            c.arrow((x + 1.6, y + 20 * k), (x + 1.6, y + volume * k), color=MARK, width=1.1)
