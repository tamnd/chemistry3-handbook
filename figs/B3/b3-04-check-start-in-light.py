"""B3, Chapter 4, fig:rpl-check-light. The experiment from light to heavy food: a after one generation, b after two, c for the plan whole, and d is the old experiment."""

from _b3 import page
from _b3_01 import words
from _b3_04 import level, tube
from chb.figlib import FULL, figure

SHOWN = {"a": {0.5: 1}, "b": {0.5: 0.5, 1: 0.5}, "c": {0: 0.5, 1: 0.5}, "d": {0: 0.5, 0.5: 0.5}}


@figure("b3-04-check-start-in-light", size=(FULL, 2.3), aspect="auto", kind="spectrum",
        alt="Four tubes. a: one band in the middle. b: two equal bands, in the middle and at the heavy place. c: two equal bands, at the light and at the heavy place. d: two equal bands, at the light place and in the middle.")
def check(c):
    page(c, FULL, 2.3)
    y, h = 0.95, 4.75
    for where, name in ((0, "light"), (0.5, "half and half"), (1, "heavy")):
        v = level(y, h, where)
        c.segment((2.75, v), (12.8, v), color="#D5D9DE", width=0.8, dash="dashed")
        words(c, 2.6, v, name, "left")
    for k, (name, shares) in enumerate(SHOWN.items()):
        x = 3.9 + 2.6 * k
        tube(c, x, y, 1.05, h, shares, 0.32)
        words(c, x, 0.45, name)
