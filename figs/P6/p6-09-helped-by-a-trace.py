"""P6, Chapter 9, fig:lef-trace. Pure ice, and ice in which a hydroxide ion walks through the net."""

from _p6_09 import (
    FULL,
    GREY,
    MANY,
    SMALL,
    STEP,
    STORE,
    near_atoms,
    page,
    random_sheet,
    water_sheet,
    words,
)
from chb.figlib import figure

COLOURS = "real"
BACK_TO = {"R": "L", "L": "R", "D": "U", "U": "D"}


def near(s, p):
    return [m for m in STEP if (*p, m) in s]


def walk(s, p, path):
    """The fault at p has one near atom. A neighbour gives it one of its two and has the fault then. path has the points in turn."""
    for q in path:
        m = next(k for k, d in STEP.items() if (p[0] + d[0], p[1] + d[1]) == q)
        assert (*q, BACK_TO[m]) in s, (p, q)
        s = (s - {(*q, BACK_TO[m])}) | {(*p, m)}
        p = q
    return s, p


def story():
    """A good sheet; an ion at (2, 0), which has given its lower atom to the outside; and a walk of five steps to the right."""
    path = ((1, 0), (1, 1), (0, 1), (0, 2), (1, 2), (1, 3))
    for seed in range(20000):
        s = near_atoms(*random_sheet(3, 4, seed))
        if (2, 0, "D") not in s:
            continue
        ion = (s - {(2, 0, "D")}) | {(3, 0, "U")}
        try:
            new, end = walk(ion, (2, 0), path)
        except AssertionError:
            continue
        assert len(near(new, end)) == 1 and all(len(near(new, (i, j))) == 2 for i in range(3) for j in range(4) if (i, j) != end)
        return s, new, ((2, 0), *path)
    raise AssertionError("no such sheet")


@figure("p6-09-helped-by-a-trace", size=(FULL, 2.55), kind="drawing",
        alt="Two pieces of flat ice with twelve molecules. Left, pure ice: no fault, and after a year nothing has turned. Right, with a "
            "trace of potassium hydroxide: a brown path leads over six lines from the place where the hydroxide ion came in to the place "
            "where it is now. On each line of the path the hydrogen atom has gone over to the other end.")
def f(c):
    page(c, FULL, 2.55)
    before, after, path = story()
    a, y = 1.32, 4.55
    for x, s in ((1.35, before), (8.2, after)):
        if s is after:
            pts = [(x + a * j, y - a * i) for i, j in path]
            c.path(pts, color=MANY, width=6.0)
            c.circle(pts[-1], 0.36, color=MANY, fill="white", width=2.0)
            words(c, pts[0][0] + 0.32, pts[0][1] - 0.45, "in here", pos="right", size=SMALL, color=MANY)
            words(c, pts[-1][0] + 0.3, pts[-1][1] - 0.42, "now here", pos="right", size=SMALL, color=MANY)
        water_sheet(c, x, y, s, 3, 4, a, big=0.21, small=0.12, reach=0.6)
    words(c, 3.33, 6.05, "pure ice: no fault", color=STORE)
    words(c, 10.18, 6.05, "a hydroxide ion walks", color=STORE)
    c.segment((6.75, 0.3), (6.75, 6.2), color=GREY, width=0.5)
    words(c, 3.33, 0.35, "after a year: no turn", size=SMALL, color=GREY)
    words(c, 10.18, 0.35, "on its path each atom changed ends", size=SMALL, color=MANY)
