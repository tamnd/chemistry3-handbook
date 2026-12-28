"""T6, Chapter 9, section 3. The share that works is an area: the curve, and a rectangle with the same area."""

# names
from _t6 import A, block, curve, page, says, under, words
from _t6_09 import depth, level, slab

from chb.figlib import FULL, figure
# end

H = 2.75


@figure("t6-09-area-under-the-profile", size=(FULL, H), kind="graph",
        alt="Two graphs beside each other for the modulus 3. On the left the area below the curve of A is shaded. On the right the same area is a rectangle at the open side with the full height and a width of one third: as if the outer third worked with full strength and the rest did nothing.")
def way(c):
    page(c, FULL, H)
    p = 3
    at = depth(c, (1.0, 1.55, 6.1, 5.5), "", "")
    under(c, at, lambda s: level(p, s), 0, 1, A)
    curve(c, at, lambda s: level(p, s), 0, 1, colour=A, width=2.2)
    words(c, 3.6, 6.2, "the real share: an area")
    at = depth(c, (7.9, 1.55, 13.0, 5.5), "", "")
    block(c, at, 1 - slab(p), 1, 1, A)
    curve(c, at, lambda s: level(p, s), 0, 1, colour=A, width=1.2, dash="dashed")
    words(c, 10.45, 6.2, "the same area as a box")
    x = at(1 - slab(p) / 2, 0.14)
    words(c, *x, "a third")
    words(c, 9.4, 3.6, "asleep", colour="mutedtext")
    words(c, 7.0, 3.6, "$=$")
    says(c, 13.35, 0.45, r"model, with $\varphi = 3$")
