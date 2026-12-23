"""S14, Chapter 9, fig:gec-the-neighbour-answers. Two atoms in four moments: three in step, and one that is not."""

from _s14 import PULL, PUSH, page
from _s14_09 import cloud

from chb.figlib import FULL, figure

# The words, and the way in which the minus end of the left and of the right atom points, in degrees.
ROWS = (("one moment", 0, 0), ("the next", 180, 180), ("another one", 0, 0), ("not in step", 0, 180))


@figure("s14-09-the-neighbour-answers", size=(FULL, 2.75), kind="orbital",
        alt="Four rows with two atoms each. In the first three rows both clouds lean to the same side, right, left and right again, so a minus end looks at a plus end, "
            "and arrows show a pull. In the last row, below a line, two minus ends look at each other, and arrows show a push; it happens less often.")
def answers(c):
    page(c, FULL, 2.75)
    xs, r = (5.35, 6.95), 0.68
    for k, (words, left, right) in enumerate(ROWS):
        y = 6.2 - 1.6 * k - (0.25 if k == 3 else 0)
        for x, turn in zip(xs, (left, right), strict=True):
            cloud(c, (x, y), r=r, lean=0.75, turn=turn)
        pull = left == right
        for x, s in zip(xs, (-1, 1), strict=True):
            near, far = x + s * (r + 0.2), x + s * (r + 1.0)
            c.arrow((far if pull else near, y), (near if pull else far, y), color=PULL if pull else PUSH, width=1.8)
        c.text((0.3, y), words, pos="right", gap=0)
        c.text((9.2, y), "plus looks at minus: a pull" if pull else "minus looks at minus: a push,", pos="right", gap=0, size="small", color=PULL if pull else PUSH)
        if not pull:
            c.text((9.2, y - 0.42), "less often", pos="right", gap=0, size="small", color=PUSH)
            c.segment((0.3, y + 0.92), (13.1, y + 0.92), color="muted", width=0.7, dash="dashed")
