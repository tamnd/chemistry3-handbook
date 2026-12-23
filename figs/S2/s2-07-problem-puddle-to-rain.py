"""S2, Chapter 7, fig:rai-problem-puddle-to-rain. Problem: a puddle, a cloud and an umbrella, with two arrows that close a ring."""

from _s2 import (
    CM,
    WATER,
    WATER_EDGE,
    Art,
    away,
    box,
    hand,
    number,
    oval,
    page,
    person,
    spline,
    yard,
)
from _s2_07 import BIG_CLOUD, down, fall, umbrella
from _s2_steam import whitecloud
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-07-problem-puddle-to-rain", size=(FULL, 3.1), kind="drawing",
        alt="On the left is a puddle. A dashed arrow with the number 1 goes up from it to a cloud. An arrow with the number 2 goes down from the cloud "
            "with the rain, to Sam under a red umbrella. Rain runs along the ground from him to the puddle.")
def problem_puddle_to_rain(c):
    page(c, FULL, 3.1)
    h = CM * 3.1 - 0.05
    yard(c, (0.05, 0.05, 13.41, h), 1.9)
    a = Art(c)
    a.shape(spline([(5.6, 1.1), (7.0, 1.18), (8.6, 1.05), (9.6, 1.1), (9.6, 0.95), (8.6, 0.85), (7.0, 0.98), (5.6, 0.85)]), WATER, WATER_EDGE, 1.0)
    a.shape(oval((4.5, 1.0), 1.9, 0.52, n=60), WATER, WATER_EDGE, 1.2)
    whitecloud(Art(c, (8.0, 6.05), 0.92), [(1.45 * x, y, r) for x, y, r in BIG_CLOUD], line="#6F7B88", fill="#D5DBE1", shade="#A9B2BC")
    who = person(c, "sam", (10.6, 0.65), 0.5, left=(-1.15, 3.4), look=(-0.5, 0.6))
    umbrella(Art(c, (10.0, 2.4), 1.0))
    hand(who, "sam", (-1.2, 3.5))
    for x, y in ((8.2, 5.0), (7.9, 4.3), (8.3, 3.6), (7.8, 2.9), (8.2, 2.2), (11.75, 4.7), (11.95, 3.8), (11.7, 2.9), (12.0, 2.0)):
        fall(a, x, y, 0.13, bun=0.6)
    away(a, (5.0, 1.75), h=3.4)
    down(c, (7.0, 5.0), (7.0, 1.6))
    number(c, (4.2, 3.3), 1)
    number(c, (6.3, 3.3), 2)
    c.path(box(0.05, 0.05, 13.41, h, 0.3), closed=True, color="#C9B99C", width=1.0)
