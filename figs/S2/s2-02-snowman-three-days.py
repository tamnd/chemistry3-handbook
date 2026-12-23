"""S2, Chapter 2, fig:thw-snowman-three-days. The opening: a snowman on Monday, Tuesday and Wednesday."""

from _s2 import Art, floor, page, person, pool, rim, spline, strip, yard
from _s2_02 import SNOW, SNOW_LINE, carrot, hat, snowman

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-snowman-three-days", size=(FULL, 3.5), kind="story",
        alt=("Three pictures of the same yard. One: snow lies on the ground, and a round snowman with a blue hat, a red scarf and a carrot "
             "nose stands between the grandfather and Sam. Two: the Sun shines, less snow is left, and the snowman is thinner and smaller. "
             "Three: the snow is not there any more, and the hat, the scarf and the carrot lie in a puddle. Sam is surprised."))
def snowman_three_days(c):
    page(c, FULL, 3.5)
    for n, b in enumerate(strip(c, 3, FULL, 3.5), 1):
        x, y = b[0], b[1]
        yard(c, b, 3.6, sun=(x + 3.4, y + 7.7) if n > 1 else None, n=n)
        a = Art(c)
        if n == 1:
            floor(c, b, 3.6, under=SNOW)
            person(c, "grandfather", (x + 0.86, y + 2.75), 0.39, left=(-0.9, 1.9), right=(0.95, 1.9), look=(1.0, 0.0))
            snowman(Art(c, (x + 2.22, y + 1.35), 0.86))
            person(c, "sam", (x + 3.55, y + 2.1), 0.42, left=(-0.95, 1.9), right=(0.95, 1.9), look=(-1.0, 0.2))
        elif n == 2:
            for q in ([(0.3, 2.9), (1.2, 3.1), (1.7, 2.8), (0.9, 2.55)], [(0.35, 0.9), (1.4, 1.75), (3.0, 1.8), (3.9, 1.1), (3.0, 0.55), (1.2, 0.45)]):
                a.shape(spline([(x + u, y + v) for u, v in q]), SNOW, SNOW_LINE, 1.0)
            snowman(Art(c, (x + 1.95, y + 1.35), 0.86), 1.0)
            person(c, "sam", (x + 3.5, y + 2.3), 0.42, left=(-0.95, 1.9), right=(0.95, 1.9), mood="flat", look=(-1.0, 0.0))
        else:
            p = Art(c, (x + 1.85, y + 1.5), 1.55)
            pool(p, rim(1.0))
            hat(Art(c, (x + 1.55, y + 1.55), 1.0))
            a.stroke([(x + 2.45, y + 1.75), (x + 2.75, y + 1.5), (x + 2.6, y + 1.25), (x + 3.0, y + 1.1)], "#8E241C", 7.4)
            a.stroke([(x + 2.45, y + 1.75), (x + 2.75, y + 1.5), (x + 2.6, y + 1.25), (x + 3.0, y + 1.1)], "#E4483C", 5.4)
            carrot(Art(c, (x + 1.35, y + 1.18), 0.9))
            person(c, "sam", (x + 3.35, y + 2.6), 0.42, left=(-0.95, 1.9), right=(0.95, 1.9), mood="o", look=(-1.0, -1.0))
