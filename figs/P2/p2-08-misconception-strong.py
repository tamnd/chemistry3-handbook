"""P2, Chapter 8, fig:pro-misconception-strong. Three boxes, and one of them is a strong acid. Which one?"""

from _p2_08 import PROTON, places

from chb.figlib import FULL, figure, tint

W, H = 4.0, 3.0
BOXES = ((8, 0), (22, 2), (0, 3))                      # whole molecules, split ones

GREY = "#C9CED6"


def whole(c, x, y):
    """A whole molecule HA: the big ball and its proton."""
    c.circle((x - 0.07, y), 0.21, n=36, fill=GREY, width=0.6)
    c.circle((x + 0.2, y), 0.11, n=24, fill=tint(PROTON, 0.25), width=0.6)


def minus(c, x, y):
    """What stays when the proton has left, with its charge."""
    c.circle((x, y), 0.21, n=36, fill=GREY, width=0.6)
    c.segment((x - 0.1, y), (x + 0.1, y), width=1.1)


def oxonium(c, x, y):
    c.circle((x, y), 0.18, n=36, fill=tint(PROTON, 0.25), width=0.6)
    c.segment((x - 0.09, y), (x + 0.09, y), width=1.1)
    c.segment((x, y - 0.09), (x, y + 0.09), width=1.1)


def key(c, x, y):
    """The three signs with their names, from (x, y) to the right."""
    whole(c, x, y)
    c.text((x + 0.4, y), "whole molecule HA", pos="right", tick=True)
    minus(c, x + 4.7, y)
    c.label((x + 5.0, y), "\\mathrm{A^-}", pos="right", tick=True)
    oxonium(c, x + 7.2, y)
    c.label((x + 7.5, y), "\\mathrm{H_3O^+}", pos="right", tick=True)


@figure("p2-08-misconception-strong", size=(FULL, 2.2), kind="particles",
        alt="Three boxes of the same size with acids in water. Box 1 has 8 whole molecules and no ions. Box 2 has 22 whole "
            "molecules, 2 minus ions and 2 oxonium ions. Box 3 has no whole molecule, 3 minus ions and 3 oxonium ions.")
def misconception_strong(c):
    for n, (hold, split) in enumerate(BOXES):
        x0 = n * (W + 0.7)
        c.path([(x0, 0), (x0 + W, 0), (x0 + W, H), (x0, H)], closed=True, width=0.9, fill="#F7F9FB")
        pts = places(hold + 2 * split, (x0 + 0.42, 0.36, x0 + W - 0.42, H - 0.36), 0.58, seed=n + 2)
        for k, (x, y) in enumerate(pts):
            (whole if k < hold else minus if k < hold + split else oxonium)(c, x, y)
        c.label((x0 + W / 2, H + 0.12), str(n + 1), pos="above", gap=0)
    key(c, 1.7, -0.7)
    c.view(-0.1, 3 * W + 1.5, -1.1, H + 0.7)
