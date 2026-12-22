"""P1, Chapter 4, fig:nuc-lab-bags. The three things that the friend does with each paper bag."""

from _p1_02 import EURO1, scale, stack
from _p1_04 import NEG, arc_pts

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them
PAPER = "#A97142"
assert round(40.78 - 3.10, 2) == 37.68      # bag A of the table in the text


def paper_bag(c, x, y, closed, words=None, w=1.7, h=2.0):
    """A bag of brown paper that stands at (x, y), open, or with its top folded over."""
    fill = tint(PAPER, 0.62)
    if closed:
        c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.72 * h), (x - w / 2, y + 0.72 * h)], closed=True, width=0.9, fill=fill)
        c.path([(x - w / 2 - 0.05, y + 0.5 * h), (x + w / 2 + 0.05, y + 0.5 * h), (x + w / 2, y + 0.75 * h), (x - w / 2, y + 0.75 * h)],
               closed=True, width=0.9, fill=tint(PAPER, 0.45))
    else:
        c.path([(x - w / 2, y + h), (x - 0.3 * w, y + 0.88 * h), (x + 0.3 * w, y + 0.88 * h), (x + w / 2, y + h)], closed=True, width=0.7,
               fill=tint(PAPER, 0.25))
        n = 8
        top = [(x + w / 2 - w * k / n, y + h - (0.09 * h if k % 2 else 0)) for k in range(n + 1)]
        c.path([(x - w / 2, y), (x + w / 2, y), *top], closed=True, width=0.9, fill=fill)
    if words:
        c.text((x, y + 0.25 * h), words, pos="center", gap=0)


@figure("p1-04-lab-bags", size=(FULL, 2.2), kind="drawing",
        alt="Three steps from left to right. First an empty open paper bag stands on a scale that shows 3.10 g, and 3.10 g is "
            "written on the bag. Then five coins lie in front of the open bag, with an arrow into it. Last, the bag with its "
            "top folded over twice stands on the scale, which shows 40.78 g.")
def bags(c):
    top = scale(c, 0, 0, "3.10 g")
    paper_bag(c, 0, top, False, "3.10 g")
    paper_bag(c, 5.6, 0, False, "3.10 g")
    for k in range(5):
        stack(c, 3.35 + 0.42 * (k % 2), 0.13 * k, 1, colour=EURO1)
    way = arc_pts(4.6, 1.95, 0.85, 175, 25, k=1.15)
    c.path([(3.75, 0.95), *way], color=NEG, width=1.1)
    c.arrow(way[-1], (5.52, 1.95), color=NEG, width=1.1)
    top = scale(c, 9.6, 0, "40.78 g")
    paper_bag(c, 9.6, top, True, "3.10 g")
    for x, words in ((0, "1. weigh it empty"), (4.8, "2. put coins in, in secret"), (9.6, "3. fold it twice, weigh it")):
        c.text((x, -0.55), words, pos="center", gap=0)
