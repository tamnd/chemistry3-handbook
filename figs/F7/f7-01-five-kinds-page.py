"""F7, Chapter 1, fig:kal-five. The five kinds of moves on one page, with one flag before and after each move."""

from _f7 import IMPROPER, INVERSION, MIRROR, SAME, TURN, around, mark, page
from _f7_01 import DARK, SHADE, flag, flat

from chb.figlib import FULL, figure


def lying(c, at, turn, flip, over):
    """An arrow head that lies on the paper: filled over the paper, open with a broken edge under it."""
    pts = flat([(-0.28, 0.0), (0.0, 0.72), (0.28, 0.42)], at, 0.9, turn, flip)
    c.path(pts, closed=True, color=DARK, fill=SHADE if over else "white", width=1.1, dash="solid" if over else "dashed")


@figure("f7-01-five-kinds-page", size=(FULL, 2.6), kind="drawing",
        alt="Five columns. E, grey: a flag that stays. C with n, blue: a flag that turns about a filled triangle. Sigma, orange: two flags on the two sides of a broken line. i, purple: a filled shape and an open one on opposite sides of a small ring. S with n, green: a filled shape that is turned about an open square and then lies under the paper, with a broken edge.")
def five(c):
    page(c, FULL, 2.6)
    names = (("E", SAME, "do nothing"), ("C_n", TURN, "turn"), (r"\sigma", MIRROR, "mirror"), ("i", INVERSION, "inversion"), ("S_n", IMPROPER, "improper turn"))
    for k, (name, color, words) in enumerate(names):
        x, y = 1.35 + 2.69 * k, 3.3
        c.label((x, 6.05), name, pos="center", color=color, size="large")
        c.text((x, 0.95), words, color=color)
        c.text((x, 0.4), ("nothing changes", "with the hand", "left and right", "through a point", "turn and mirror")[k], size="footnotesize", tick=True)
        if k:
            c.segment((x - 1.345, 0.25), (x - 1.345, 6.3), color="light", width=0.7)
        if k == 0:
            flag(c, (x - 0.3, y - 0.7), 0, False, 1.5)
        elif k == 1:
            for a in (0, 120):
                flag(c, flat([(0, 0.3)], (x, y - 0.2), 1, a)[0], a, False, 1.0)
            around(c, (x, y - 0.2), 1.45, 88, -56 + 92)
            mark(c, (x, y - 0.2), 3, 0.2)
        elif k == 2:
            c.segment((x, 1.6), (x, 5.2), color=MIRROR, width=1.6, dash="dashed")
            flag(c, (x + 0.3, y - 0.7), 0, False, 1.5)
            flag(c, (x - 0.3, y - 0.7), 0, True, 1.5)
        elif k == 3:
            lying(c, (x, y + 0.45), -35, False, True)
            lying(c, (x, y - 0.45), 145, False, False)
            c.segment((x + 0.4, y + 0.9), (x - 0.4, y - 0.9), color=INVERSION, width=1.4, dash="dotted")
            mark(c, (x, y), 1, 0.26)
        else:
            for a, over in ((0, True), (90, False)):
                lying(c, flat([(0, 0.4)], (x + 0.15, y - 0.2), 1, a)[0], a, False, over)
            around(c, (x + 0.15, y - 0.2), 1.3, 80, 75, IMPROPER)
            mark(c, (x + 0.15, y - 0.2), 4, 0.24, improper=True)
