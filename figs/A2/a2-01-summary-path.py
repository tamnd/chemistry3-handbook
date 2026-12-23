"""A2, Chapter 1, fig:clu-summary. The way of a case, from the percent to the verdict and back to the first page."""

from _a2 import CARBON, GREY, MASS, WRONG, page
from _a2_01 import words
from _a2_ideas import box, link

from chb.figlib import FULL, figure

H = 1.6
STEPS = (("percent", "62.04 \\% C", MASS), ("formula", "C$_3$H$_6$O", MASS), ("$D$", "1", GREY), ("list", "nine", GREY), ("clues", "strike out", CARBON), ("verdict", "propanone", WRONG))


@figure("a2-01-summary-path", size=(FULL, H), aspect="auto", kind="story",
        alt="Six boxes in a row with arrows: percent, 62.04 percent C; formula, C3H6O; D, 1; list, nine; clues, strike out; verdict, propanone. A long arrow goes from the verdict back to "
            "the first box, with the words: does each clue still fit?")
def path(c):
    page(c, FULL, H)
    boxes = []
    for k, (head, value, ink) in enumerate(STEPS):
        x = 1.07 + 2.262 * k
        boxes.append(box(c, x, 2.6, 1.84, 0.85, head, ink, strong=k in (0, 5)))
        words(c, x, 3.45, value, "mutedtext")
    for a, b in zip(boxes, boxes[1:], strict=False):
        link(c, a, b)
    xa, xb = boxes[-1][0], boxes[0][0]
    c.path([(xa, 2.12), (xa, 1.05), (xb, 1.05)], color=WRONG, width=1.1, dash="dashed")
    c.arrow((xb, 1.05), (xb, 2.12), color=WRONG, width=1.1)
    words(c, 6.7, 0.5, "does each clue still fit?", WRONG)
