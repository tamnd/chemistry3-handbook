"""P6, Chapter 11, fig:rdf-push. Where the third rod can go when the first two are near and when they are far."""

from _p6_11 import ENERGY, FULL, MANY, THREE, arrow, line_with_rods, page, words

from chb.figlib import figure


@figure("p6-11-push-from-behind", size=(FULL, 2.9), kind="drawing",
        alt="Two groups of lines with ten places. On the left the blue and the red rod touch at the left end, and five lines "
            "show the five places of the brown rod to their right. On the right the blue rod is at the left end, the red one "
            "is six places farther, and the brown rod has one place left. An arrow pushes the red rod to the left.")
def fig(c):
    page(c, FULL, 2.9)
    for x, title, blue, red in ((0.6, "first two rods touch", 1, 3), (7.3, "first two rods far apart", 1, 7)):
        words(c, x + 2.75, 6.75, title)
        free = [w for w in THREE if w[:2] == (blue, red)]
        for i, w in enumerate(free):
            line_with_rods(c, x, 5.4 - 0.75 * i, 0.55, 10, w, h=0.5)
        words(c, x + 2.75, 0.9, f"places for the third rod: {len(free)}", color=MANY)
        if red == 7:
            y = 4.15
            arrow(c, (x + 4.3, y), (x + 3.2, y), color=ENERGY, width=1.8)
            words(c, x + 2.75, y - 0.6, "The third rod hits from the right.")
            words(c, x + 2.75, y - 1.1, "Nothing hits from the gap.")
