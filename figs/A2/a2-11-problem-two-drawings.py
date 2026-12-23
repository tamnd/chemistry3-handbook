"""A2, Chapter 11, fig:noe-two-drawings. Number 9, number 10, and number 9 once more, turned over."""

from _a2_11 import FULL, SUSPECTS, figure, frames, page, ring


@figure("a2-11-problem-two-drawings", size=(FULL, 1.8), aspect="auto", kind="structure",
        alt="Three rings J, K and L with the OH on top. J: the propan-2-yl group at the third corner on the right, and the CH3 group at the bottom. K: the CH3 group "
            "at the third corner on the right, and the propan-2-yl group at the bottom. L: the propan-2-yl group at the third corner on the "
            "left, and the CH3 group at the bottom.")
def three(c):
    page(c, FULL, 1.8)
    for (x, _, _), n, side in zip(frames(c, "JKL", 3.95), (9, 10, 9), (1, 1, -1), strict=True):
        ring(c, SUSPECTS[n], x, 2.0, 0.68, side=side, middle="all")
