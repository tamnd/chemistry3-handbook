"""T1, Chapter 5, Section 6. Three branches: back, past and away."""

from _t1 import GONE, ROUND, arrow, page, words
from _t1_02 import card
from _t1_05 import block, joint

from chb.figlib import FULL, figure

H = 2.6
PAST = "#B45309"
ROADS = [("back", "recycle", "What piles up?", ROUND), ("past", "bypass", "How long are the arms?", PAST), ("away", "purge", "What leaves with it?", GONE)]


@figure("t1-05-three-roads-compared", size=(FULL, H), kind="drawing",
        alt="Three panels with the same box in a pipe. Recycle: the branch behind the box goes back to a point before it; ask what piles up. Bypass: the branch before the box goes past it and meets the stream behind it; ask how long the arms are. Purge: the branch behind the box leaves for good; ask what leaves with it.")
def way(c):
    page(c, FULL, H)
    for k, (go, name, ask, colour) in enumerate(ROADS):
        x0 = 0.1 + 4.46 * k
        card(c, x0, 0.15, x0 + 4.3, 6.45)
        words(c, x0 + 2.15, 5.95, go, size="large", colour=colour)
        y, a, b, m = 3.05, x0 + 0.95, x0 + 3.35, x0 + 2.15
        block(c, m, y, "box", 1.2, 0.95)
        arrow(c, [(x0 + 0.1, y), (a - 0.17 if go != "away" else m - 0.6, y)])
        if go != "away":
            joint(c, a, y)
            arrow(c, [(a + 0.17, y), (m - 0.6, y)])
        joint(c, b, y)
        arrow(c, [(m + 0.6, y), (b - 0.17, y)])
        arrow(c, [(b + 0.17, y), (x0 + 4.2, y)])
        if go == "back":
            arrow(c, [(b, y + 0.17), (b, y + 1.4), (a, y + 1.4), (a, y + 0.17)], "round", colour, 1.6)
        elif go == "past":
            arrow(c, [(a, y + 0.17), (a, y + 1.4), (b, y + 1.4), (b, y + 0.17)], "mass", colour, 1.6)
        else:
            arrow(c, [(b, y + 0.17), (b, y + 1.6)], "gone", colour, 1.6)
        words(c, m, 1.55, name, colour=colour)
        words(c, m, 0.85, ask)
