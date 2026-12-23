"""O1, Chapter 6, fig:mir-mix-flips. A chair with two upright groups, and three drawings of what a flip makes of it."""

from _o1_05r import OUTWARD, UPRIGHT, draw_chair, page, words

from chb.figlib import FULL, figure

H = 3.0
START = ({0: {"up": "Cl"}, 1: {"down": "CH3"}}, 0)
AFTER = (("A", {0: {"down": "Cl"}, 1: {"up": "CH3"}}, 1), ("B", {0: {"up": "Cl"}, 1: {"down": "CH3"}}, 1),
         ("C", {0: {"up": "Cl"}, 1: {"up": "CH3"}}, 1))


@figure("o1-06-mixed-flips", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four chairs with chlorine and a methyl group on neighbour corners. The first one, before the flip, has chlorine upright and up and "
            "methyl upright and down. Of the three others, all in the other chair, A has chlorine upright and down and methyl upright and up, B has "
            "both groups outward, chlorine up and methyl down, and C has chlorine outward and methyl upright, both up.")
def flips(c):
    page(c, FULL, H)
    draw_chair(c, (2.6, 3.8), START[0], 0.95, START[1], colors=(UPRIGHT, OUTWARD))
    words(c, 2.6, 1.7, "before the flip", color="mutedtext")
    c.path([(4.75, 3.8), (5.75, 3.8)], color="ink", width=0.9, arrow="->")
    for (letter, groups, high), (x, y) in zip(AFTER, ((7.9, 5.6), (11.5, 3.8), (7.9, 1.7)), strict=True):
        words(c, x - 1.75, y + 1.0, letter, color="accent")
        draw_chair(c, (x, y), groups, 0.85, high, colors=(UPRIGHT, OUTWARD))
