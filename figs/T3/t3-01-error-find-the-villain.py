"""T3, Chapter 1, fig:www-error-find-the-villain. A poster with one guilty face, and the chain of six decisions."""

from itertools import pairwise

from _t3 import MARK, MASS, RIGHT, WRONG, box, link, page, tint, words
from _t3_01 import rect
from chb.figlib import FULL, figure


@figure("t3-01-error-find-the-villain", size=(FULL, 2.9), kind="drawing",
        alt="Left, a poster with a dark face and the word guilty, crossed out. Right, a chain of six boxes: waste goes into the "
            "ditch, the board takes the field, the lid is carried away, the pit is found and the school moves, houses with cellars,"
            " a sewer in gravel. An open ring at each box is a place where a question fits.")
def views(c):
    page(c, FULL, 2.9)
    rect(c, 0.4, 1.4, 3.6, 6.4, "ink", "#B8860B", 0.88, 1.2)
    words(c, 2.0, 5.95, "GUILTY")
    c.circle((2.0, 4.35), 0.62, fill=tint("#374151", 0.35), color="ink", width=1.2)
    c.path([(0.95, 2.4), (1.15, 3.2), (1.6, 3.55), (2.4, 3.55), (2.85, 3.2), (3.05, 2.4)], closed=True, fill=tint("#374151", 0.35), color="ink", width=1.2)
    words(c, 2.0, 1.85, "one person")
    c.segment((0.3, 1.3), (3.7, 6.5), color=WRONG, width=2.2, layer=MARK)
    steps = [["waste goes", "into the ditch"], ["the board takes", "the field"], ["the lid is", "carried away"], ["a pit is found,", "the school moves"], ["houses", "with cellars"], ["a sewer", "in gravel"]]
    b = []
    for i, t in enumerate(steps):
        x = 5.75 + 3.0 * (i if i < 3 else 5 - i)
        y = 4.75 if i < 3 else 1.95
        b.append(box(c, x, y, 2.5, 1.1, t, MASS))
        up = 0.85 if i < 3 else -0.85
        c.circle((x, y + up), 0.17, color=RIGHT, width=1.4, fill="#FFFFFF")
        words(c, x, y + up, "?", colour=RIGHT, size="scriptsize")
    for p, q in pairwise(b):
        link(c, p, q)
    words(c, 8.75, 6.35, "six places where a question fits", colour=RIGHT)
    words(c, 2.0, 0.75, "nothing to repair", colour=WRONG)
