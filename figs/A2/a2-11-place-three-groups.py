"""A2, Chapter 11, fig:noe-place-three. Twelve drawings of carvacrol: the ring turned to six positions, and turned over."""

from _a2_11 import FULL, figure, frames, page, ring

SHIFT = ((-0.3, -0.28, -0.2, 0.2, 0.2, 0.2), (0.2, -0.25, -0.25, -0.23, 0.1, 0.25))    # room for the letters at the sides, in cm


@figure("a2-11-place-three-groups", size=(FULL, 3.05), aspect="auto", kind="structure",
        alt="Two rows with six drawings each. In the upper row the same drawing of a ring with OH, CH3 and a propan-2-yl group is turned "
            "with the clock by one corner from picture to picture. In the lower row the drawing is turned over and then turned in "
            "the same six steps. All twelve show one substance.")
def twelve(c):
    page(c, FULL, 3.05)
    for y, title, flip, shift in ((3.95, "turned by one corner each time", False, SHIFT[0]), (0.05, "turned over, and then turned again", True, SHIFT[1])):
        frames(c, (title,), y + 3.05, foot=y)
        for k in range(6):
            ring(c, "carvacrol", 1.25 + 2.19 * k + shift[k], y + 1.55, 0.35, turn=60 * k, flip=flip, middle="all")
