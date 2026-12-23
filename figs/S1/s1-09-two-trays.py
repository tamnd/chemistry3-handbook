"""S1, Chapter 9, fig:grn-two-trays. The opening: water on one tray and sand on the other."""

from _s1 import CM, TABLE, Art, ground, jug, page, person
from _s1_09 import heap, pool, tray

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-09-two-trays", size=(FULL, 3.1), kind="drawing",
        alt="Three people stand behind a table. On the left, in front of Mai, a tray with water that lies flat. On the right, in front of Sam, a tray with "
            "a heap of sand. The grandfather stands between them, and two empty jugs are beside him.")
def two_trays(c):
    page(c, FULL, 3.1)
    b = (0.05, 0.05, 13.4, CM * 3.1 - 0.05)
    ground(c, *b)
    person(c, "grandfather", (6.73, 1.9), 0.62, left=(-1.3, 2.4), right=(1.3, 2.4), look=(-0.6, -0.8))
    person(c, "mai", (2.6, 1.75), 0.68, left=(-1.2, 2.2), right=(1.2, 2.2), mood="o", look=(0.3, -1))
    person(c, "sam", (10.86, 1.75), 0.68, left=(-1.2, 2.2), right=(1.2, 2.2), mood="o", look=(-0.3, -1))
    ground(c, *b, floor=3.7, wall=None, under=TABLE)
    jug(Art(c, (6.15, 2.35), 0.62), water=False)
    jug(Art(c, (7.35, 1.95), 0.62, flip=True), water=False)
    t = Art(c, (2.85, 1.45), 2.65)
    tray(t)
    pool(t, 0.66)
    t = Art(c, (10.6, 1.45), 2.65)
    tray(t)
    heap(Art(c, (10.6, 1.2)), "sand", 1.45)
