"""S1, Chapter 8, fig:bnd-towel-four-ways. Mai and a towel: squash, bend, twist, stretch, without words."""

from _s1 import Art, hand, page, person, strip
from _s1_08 import towel_move

from chb.figlib import FULL, figure

COLOURS = "real"
W = (("squash", 0.72, 0.62, 2.55), ("bend", 0.62, 0.6, 2.75), ("twist", 1.3, 0.62, 2.55), ("stretch", 1.62, 0.66, 2.55))


@figure("s1-08-towel-four-ways", size=(FULL, 1.85), kind="story",
        alt="Four pictures of Mai with a rolled pink towel. One: she pushes it from both sides, and it is short and thick. Two: she bends it, and its two ends are up. Three: her hands turn, and the "
            "towel is twisted like a rope. Four: her hands pull away from each other, and the towel is long and thin.")
def four_ways(c):
    page(c, FULL, 1.85)
    for (x0, y0, x1, _), (move, reach, size, y) in zip(strip(c, 4, FULL, 1.85, gap=0.2, behind=lambda k, b: None), W, strict=True):
        x, s = (x0 + x1) / 2, 0.56
        who = person(c, "mai", (x, y0 + 0.3), s, left=(-reach, y), right=(reach, y), look=(0, -1))
        a = Art(c, (x, y0 + 0.3 + s * (y - (0.6 * size / s if move == "bend" else 0))), size)
        towel_move(a, move, hands=False)
        for q in (-reach, reach):
            hand(who, "mai", (q, y))
