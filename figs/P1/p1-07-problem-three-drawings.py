"""P1, Chapter 7, fig:per-problem-three-drawings. Three drawings of the outer electrons of an oxygen atom, for a problem."""

from _p1_07 import boxes

from chb.figlib import WIDE, figure

PAIR = ((0.33, True), (0.67, False))
SAME = ((0.33, True), (0.67, True))
UP, DOWN, NONE = ((0.5, True),), ((0.5, False),), ()
DRAWINGS = {"A": (PAIR, PAIR, NONE), "B": (SAME, UP, DOWN), "C": (PAIR, UP, UP)}


@figure("p1-07-problem-three-drawings", size=(WIDE, 1.05), kind="drawing",
        alt="Three drawings, each with one box for 2s and three boxes for 2p. In all three 2s has a pair. In A the first two boxes of 2p have a "
            "pair and the third is empty. In B the first box has two arrows that both point up, and the others have one arrow each, one up and "
            "one down. In C the first box has a pair and the others have one arrow each, both up.")
def three_drawings(c):
    for i, (name, rooms) in enumerate(DRAWINGS.items()):
        x0 = 4.1 * i
        assert sum(map(len, rooms)) == 4
        c.text((x0, 1.25), name, pos="right", gap=0, size="large")
        x = boxes(c, x0, 0, [PAIR], "2s", u=0.75)
        boxes(c, x + 0.25, 0, list(rooms), "2p", u=0.75)
    c.view(-0.1, 11.6, -0.65, 1.6)
