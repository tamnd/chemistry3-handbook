"""E1, Chapter 13, fig:cla-who-was-not-asked. Two groups of twenty, with and without the new substance."""

from _e1 import page
from _e1_13 import FRONT, PLUM, note, quad, wilson
from _e1_13b import face

from chb.figlib import FULL, figure, tint

GROUPS = (("cream with X", 18, FRONT), ("the same cream without X", 17, PLUM))
FOUND = [tuple(round(100 * v) for v in wilson(yes, 20)) for _, yes, _ in GROUPS]
assert FOUND == [(70, 97), (64, 95)]


@figure("e1-13-who-was-not-asked", size=(FULL, 2.75), kind="drawing",
        alt="Two groups of twenty faces. With the substance X 18 smile, and without it 17 smile. Under them two bars on one axis from 50 to 100 percent: 70 to 97 and "
            "64 to 95. They lie nearly on top of each other.")
def groups(c):
    page(c, FULL, 2.75)
    for g, (name, yes, colour) in enumerate(GROUPS):
        x = 0.75 + 6.9 * g
        note(c, x + 2.52, 6.6, name, "center", colour)
        for k in range(20):
            face(c, x + 0.56 * (k % 10), 5.75 - 0.68 * (k // 10), 0.24, k < yes)
        note(c, x + 2.52, 4.4, f"{yes} of 20: smoother", "center")
    x0, up, y0 = 3.2, 0.185, 1.1
    c.segment((x0, y0), (x0 + 50 * up, y0), width=1.0)
    for p in range(50, 101, 10):
        c.segment((x0 + up * (p - 50), y0), (x0 + up * (p - 50), y0 - 0.1), width=0.8)
        note(c, x0 + up * (p - 50), y0 - 0.35, rf"{p}\,\%", "center")
    for k, ((_, yes, colour), (low, high)) in enumerate(zip(GROUPS, FOUND)):
        y = y0 + 1.75 - 0.8 * k
        quad(c, x0 + up * (low - 50), y - 0.2, x0 + up * (high - 50), y + 0.2, color=colour, width=1.0, fill=tint(colour, 0.65))
        c.circle((x0 + up * (5 * yes - 50), y), 0.12, color="ink", width=0.8, fill=colour)
        note(c, 2.9, y, ("with X", "without X")[k], "left", colour)
