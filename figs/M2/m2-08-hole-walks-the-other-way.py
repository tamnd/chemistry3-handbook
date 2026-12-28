"""M2, Chapter 8, fig:mse-hole. A row of eight seats at four moments: the electrons step to the left, the empty seat goes to the right."""

from _m2_08 import ATOM, ELECTRON, FULL, HOLE, figure, page, say

N, STEP, X = 8, 1.15, 3.0
KEPT = 3                                                               # the electron that is drawn full, to follow it


def row(free):
    """Which electron sits on each seat when the empty seat is at `free`. It began on seat 0."""
    return [None if s == free else (s + 1 if s < free else s) for s in range(N)]


assert row(0) == [None, 1, 2, 3, 4, 5, 6, 7] and row(3) == [1, 2, 3, None, 4, 5, 6, 7]


@figure("m2-08-hole-walks-the-other-way", size=(FULL, 2.7), kind="drawing",
        alt="Four rows of eight seats, one below the other. In the first row the first seat is empty. In each later row the electron at the right of the empty seat has moved one "
            "seat to the left, so that the empty seat is one place farther to the right. One electron is drawn full: it moves only once.")
def walk(c):
    page(c, FULL, 2.7)
    for j, free in enumerate((0, 1, 2, 3)):
        y = 5.4 - 1.25 * j
        say(c, 0.3, y, ("at first", "one step", "two steps", "three steps")[j], pos="right")
        for s, who in enumerate(row(free)):
            x = X + STEP * s
            c.segment((x - 0.4, y - 0.36), (x + 0.4, y - 0.36), color=ATOM, width=1.6)
            if who is None:
                c.circle((x, y), 0.26, color=HOLE, width=1.4, fill="white")
            else:
                c.circle((x, y), 0.26, color=ELECTRON, width=1.0, fill=ELECTRON if who == KEPT else "#C7D5F8")
        if j:
            a = X + STEP * free
            c.path([(a - 0.12, y + 0.78), (a - STEP + 0.12, y + 0.78)], color=ELECTRON, width=1.1, arrow="->")
    c.path([(X + 0.2, 0.75), (X + 3 * STEP, 0.75)], color=HOLE, width=1.4, arrow="->")
    say(c, X + 3 * STEP + 0.2, 0.75, "way of the empty seat", pos="right", color=HOLE)
    c.path([(X + 6.4 * STEP, 6.25), (X + 5.2 * STEP, 6.25)], color=ELECTRON, width=1.4, arrow="->")
    say(c, X + 5.1 * STEP, 6.25, "way of the electrons", pos="left", color=ELECTRON)
