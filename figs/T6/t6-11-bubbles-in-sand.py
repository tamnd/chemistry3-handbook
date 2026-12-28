"""T6, Chapter 11, section 3. Bubbles that carry gas past the grains."""

# names
import math

from _t6 import A, B, LINE, mol, page, rect, says, tint, words
from _t6_09 import CLAY, same
from _t6_11 import GAS, grain, packed, two

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("t6-11-bubbles-in-sand", size=(FULL, H), kind="drawing",
        alt="On the left a vessel with small grains and three clear bubbles that grow on their way up. In the grains violet A turns to ringed B. In a bubble A stays A. On the right two streams: 7 of 10 parts of the gas go through the grains and come out with 5 percent of A, 3 of 10 go up in bubbles and keep all their A. Together a third of A is left.")
def way(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 0.8, 5.2, 1.2, 6.2
    holes = ((2.0, 2.1, 0.32), (3.9, 3.35, 0.52), (2.2, 4.9, 0.78))
    for i, (x, y) in enumerate(packed(x0 + 0.03, y0 + 0.03, x1 - 0.03, 6.0, 0.13, shake=0.7)):
        if all(math.dist((x, y), h[:2]) > h[2] + 0.12 for h in holes):
            grain(c, x, y, 0.1)
    for x, y, r in holes:
        c.circle((x, y), r, color=GAS, width=1.6, fill="#ffffff")
    c.path([(x0, y1 + 0.5), (x0, y0), (x1, y0), (x1, y1 + 0.5)], color=LINE, width=2.2)
    for x, y in ((2.0, 2.1), (3.75, 3.25), (4.05, 3.5), (1.9, 5.1), (2.45, 5.0), (2.15, 4.55), (2.7, 4.72)):
        mol(c, x, y, "A", 0.09)
    for x, y, k in ((1.25, 1.6, "A"), (3.1, 1.75, "A"), (4.6, 1.7, "A"), (1.3, 3.1, "A"), (2.75, 2.95, "B"), (4.75, 2.6, "B"), (1.45, 3.75, "B"), (3.4, 4.6, "B"), (4.5, 4.7, "B"), (3.6, 5.6, "B"), (4.7, 5.65, "B")):
        mol(c, x, y, k, 0.09)
    for x in (1.6, 3.0, 4.4):
        c.arrow((x, 0.5), (x, 1.1), color=GAS, width=1.8)
    # two streams
    left = 0.3 + 0.7 * 0.05
    same(left, 0.335, 3)
    words(c, 9.9, 6.95, "What leaves, for 100 parts of A")
    for y, h, t in ((2.2, 2.45, ["70 through", "the grains"]), (4.75, 1.05, ["30 in", "bubbles"])):
        rect(c, 7.6, y, 8.6, y + h, colour=A, width=1.0, fill=tint(A, 0.5))
        words(c, 7.4, y + h / 2, t, pos="left", gap=0)
    c.path([(8.8, 5.27), (10.6, 5.27)], color=GAS, width=2.0, arrow="->")
    c.path([(8.8, 3.42), (10.6, 3.42)], color=CLAY, width=2.0, arrow="->")
    rect(c, 10.8, 4.75, 11.8, 5.8, colour=A, width=1.0, fill=tint(A, 0.5))
    rect(c, 10.8, 2.2, 11.8, 2.2 + 2.45 * 0.05, colour=A, width=1.0, fill=tint(A, 0.5))
    rect(c, 10.8, 2.2 + 2.45 * 0.05, 11.8, 4.65, colour=B, width=1.0, fill=tint(B, 0.75))
    words(c, 12.0, 5.27, "30 of A", pos="right", gap=0)
    words(c, 12.0, 3.4, "66.5 of B", pos="right", gap=0)
    words(c, 12.0, 2.25, "3.5 of A", pos="right", gap=0)
    words(c, 9.7, 1.35, "A third of A was never near a grain.")
    says(c, 13.35, 0.35, "invented shares, drawn not to scale")
