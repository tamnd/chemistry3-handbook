"""S14, Chapter 4, fig:shr-solution-six-drawings. The repairs of a, c, d and f."""

from _s14_04 import AMMONIA, CO2, HCL, WATER, draw, page, words
from chb.figlib import FULL, figure

assert all(d.full for d in (AMMONIA, CO2, HCL, WATER))


@figure("s14-04-solution-six-drawings", size=(FULL, 1.3), kind="drawing",
        alt="Four drawings. a: ammonia, now with a lone pair on N. c: carbon dioxide with two lines on each side. d: hydrogen chloride with a "
            "third lone pair on Cl. f: water with O in the middle and two new lines.")
def repairs(c):
    page(c, FULL, 1.3)
    draw(c, AMMONIA, (1.8, 2.0), bond=0.98, new_lone={0: 1})
    draw(c, CO2, (4.5, 1.8), bond=0.98, new={(0, 1): 1, (1, 2): 1})
    draw(c, HCL, (8.1, 1.8), bond=0.98, angles={1: [90, 270, 0]}, new_lone={1: 1})
    draw(c, WATER, (11.8, 2.0), bond=1.05, new={(0, 1): 1, (0, 2): 1})
    for x, name in ((1.8, "a"), (5.48, "c"), (8.64, "d"), (11.8, "f")):
        words(c, (x, 0.4), name, colour="muted")
