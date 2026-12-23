"""A2, Chapter 11, fig:noe-check-same. Four drawings on turned rings: A carvacrol, B thymol, C carvacrol turned over, D number 8."""

from _a2_11 import FULL, SUSPECTS, figure, frames, page, ring

FOUR = (("A", 6, 60, False), ("B", 5, 240, False), ("C", 6, 300, True), ("D", 8, 120, False))


@figure("a2-11-check-same-or-not", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Four drawings A, B, C and D of a ring with OH, CH3 and a propan-2-yl group. Row from the OH, with the clock. "
            "A: OH, CH3, H, H, propan-2-yl, H. B: OH, propan-2-yl, H, H, CH3, H. C: OH, H, propan-2-yl, H, H, CH3. "
            "D: OH, CH3, H, propan-2-yl, H, H.")
def four(c):
    page(c, FULL, 1.75)
    for (name, n, turn, flip), (x, _, _) in zip(FOUR, frames(c, "ABCD", 3.75), strict=True):
        ring(c, SUSPECTS[n], x, 1.9, 0.56, turn=turn, flip=flip)
