"""S15, Chapter 5, fig:pct-ch2o-in-balls. One, three and six units with one C, two H and one O."""

from _s15 import page
from _s15_05 import ball, words

from chb.figlib import FULL, figure


@figure("s15-05-ch2o-in-balls", size=(FULL, 1.75), kind="particles",
        alt="Three groups of balls in columns. The first has 1 C, 2 H and 1 O. The second has 3 C, 6 H and 3 O. The third has 6 C, 12 H and 6 O.")
def f(c):
    page(c, FULL, 1.75)
    for x, n in ((2.2, 1), (6.67, 3), (11.1, 6)):
        for k in range(n):
            y = 1.15 + 0.54 * k
            for dx, s in ((-1.0, "C"), (-0.3, "H"), (0.2, "H"), (0.95, "O")):
                ball(c, x + dx, y, s, r=0.26)
        words(c, x, 0.4, f"{n} C, {2 * n} H, {n} O")
