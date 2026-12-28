"""T6, Chapter 9, section 3. The level of A in a slab for four values of the modulus."""

# names
from _t6 import RIGHT, TANK, TUBE, WRONG, curve, page, says, words
from _t6_09 import depth, level, same

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("t6-09-four-profiles", size=(FULL, H), kind="graph",
        alt="Four curves of the level of A in half a slab, from the middle to the open side, where all are 1. In the middle the curve for the modulus 0.5 has 0.89, for 1 it has 0.65, for 3 it has 0.10, and for 10 practically nothing. The last one rises only in the outer tenth or so.")
def way(c):
    page(c, FULL, H)
    at = depth(c, (1.3, 1.75, 10.0, 6.3))
    for p, colour, u, dy, t in ((0.5, TANK, 0.12, -0.33, "0.5"), (1, RIGHT, 0.62, -0.42, "1"), (3, TUBE, 0.45, 0.42, "3"), (10, WRONG, 0.68, 0.42, "10")):
        curve(c, at, lambda s, p=p: level(p, s), 0, 1, colour=colour, width=2.2)
        x, y = at(u, level(p, u))
        words(c, x, y + dy, rf"$\varphi = {t}$", colour=colour)
    words(c, 11.85, 5.6, "In the middle:")
    for k, (p, colour, t) in enumerate(((0.5, TANK, "0.89"), (1, RIGHT, "0.65"), (3, TUBE, "0.10"), (10, WRONG, "0.0001"))):
        same(level(p, 0), float(t), len(t) - 2)
        words(c, 11.85, 5.0 - 0.52 * k, t, colour=colour)
    says(c, 13.35, 0.4, "model")
