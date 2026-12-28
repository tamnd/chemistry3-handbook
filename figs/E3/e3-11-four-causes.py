"""E3, Chapter 11, fig:hur-four-causes. Four causes, their signs, their speed and what stops them."""

from _e3 import bubble, drop
from _e3_11 import FULL, LIVE, PROTEIN, coil, figure, grid, page, rod


@figure("e3-11-four-causes", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A table with four columns. Microbes: acid, gas, slime, colours, mostly in hours to days, stopped by heat, cold, dryness and "
            "acid. Enzymes: a brown cut, in minutes to hours, stopped by heat and acid. Air: a smell of old paint, in weeks to months, "
            "stopped by a pack without oxygen. Water: soft or hard, in hours to days, stopped by a tight pack.")
def four_causes(c):
    page(c, FULL, 2.5)
    w = [2.05, 2.8, 2.8, 2.8, 2.8]
    rod(c, 3.28, 5.95, 0.5, 0.11, 20)
    rod(c, 3.85, 5.85, 0.5, 0.11, -30, LIVE)
    coil(c, 6.37, 5.9, 0.8, 3, 0.13, PROTEIN)
    for x, y in ((9.0, 5.83), (9.35, 5.98)):
        bubble(c, x, y, 0.15)
    drop(c, 11.97, 5.78, 0.17)
    grid(c, 0.12, 5.6, ["", "microbes", "enzymes", "air", "water"], w, [
        [["the sign"], ["acid, gas, slime,", "fur, colours"], ["a brown cut,", "a grey pea"], ["a smell of", "old paint"], ["soft biscuit,", "hard bread"]],
        [["the speed"], ["hours to days,", "they become more"], ["minutes to hours"], ["weeks to months"], ["hours to days"]],
        [["what", "stops it"], ["heat, cold, acid,", "little water"], ["heat;", "acid slows it"], ["a pack without", "oxygen; cold"], ["a tight pack"]],
    ], [1.55, 1.55, 1.55])
