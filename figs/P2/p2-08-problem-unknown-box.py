"""P2, Chapter 8, fig:pro-problem-unknown-box. A weak acid that you do not know, counted in a box."""

from _p2_08 import PROTON, places

from chb.figlib import FULL, figure, tint

W, H = 9.0, 3.3
HOLD, SPLIT = 17, 3                                    # hydrogen fluoride with 0.020 mol/L has 3.4 of 20 split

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


@figure("p2-08-problem-unknown-box", size=(FULL, 2.55), kind="particles",
        alt="A box with 17 whole molecules of an acid, 3 minus ions and 3 oxonium ions. Water is left out.")
def problem_unknown_box(c):
    c.path([(0, 0), (W, 0), (W, H), (0, H)], closed=True, width=0.9, fill="#F7F9FB")
    for k, (x, y) in enumerate(places(HOLD + 2 * SPLIT, (0.45, 0.4, W - 0.45, H - 0.4), 0.8, seed=5)):
        (whole if k < HOLD else minus if k < HOLD + SPLIT else oxonium)(c, x, y)
    key(c, 0.2, -0.65)
    c.view(-0.8, W + 0.8, -1.0, H + 0.1)
