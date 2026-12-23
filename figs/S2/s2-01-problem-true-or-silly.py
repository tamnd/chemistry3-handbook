"""S2, Chapter 1, fig:pud-problem-true-or-silly. Four cards: a dog that drinks from the air, wind over a puddle, a ghost with a puddle, a star under a bowl."""

from _s2 import POOL, bowl_over, cards, drop, gust, page, pool, rim, star, tray
from _s2_01 import dog, ghost

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-01-problem-true-or-silly", size=(FULL, 1.7), kind="story",
        alt="Four cards. A: a dog lifts its head and licks at drops in the air. B: wind blows over a puddle. C: a white ghost carries a puddle. D: a star "
            "of water on a tray, under a clear bowl.")
def problem_true_or_silly(c):
    page(c, FULL, 1.7)
    one, two, three, four = cards(c, 1.7, "ABCD")
    dog(one.sub((-0.4, 0.4), 0.7, turn=-32))
    for p in ((-1.2, 1.65), (-0.75, 1.85), (-0.3, 2.1)):
        drop(one, p, 0.11)
    gust(two.sub((-1.15, 1.75), 1.2), 1.55)
    pool(two.sub((0, 0.55), 1.15), rim(1.0))
    ghost(three.sub((0, 0.1), 1.0))
    pool(three.sub((0, 0.75), 0.95), rim(1.0, [(x, 0.8 * y) for x, y in POOL]))
    tray(four.sub((0, 0.75)), 1.28, 0.62)
    star(four.sub((0, 0.75), 0.72))
    bowl_over(four.sub((0, 0.62)), 1.0)
