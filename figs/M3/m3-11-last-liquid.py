"""M3, Chapter 11, Section 11.2. A crystal like a tree, and what the last liquid holds."""

# names
import math

from _m3 import CERAMIC, METAL, curve, mark, page, plot, rect, says, words
from _micro import clip

from chb.figlib import FILL, FULL, MAIN, MARK, figure
# end

H = 2.65


@figure("m3-11-last-liquid", size=(FULL, H), kind="mechanism",
        alt="Left, two crystals with arms and side arms, and between the arms a darker liquid. Right, a graph: the content of the liquid stays near 1 percent for long and climbs steeply when the last tenth is left.")
def draw(c):
    page(c, FULL, H)
    x0, y0, w, h = 0.25, 1.3, 5.0, 4.6
    rect(c, x0, y0, x0 + w, y0 + h, width=0.8, fill="#F4A261", layer=FILL)
    for mx, turn, reach in ((x0 + 1.3, 0, 1.45), (x0 + 3.9, 0, 1.45)):
        for side in range(2):
            up = 1 if side else -1
            c.segment((mx, y0 + h / 2), (mx, y0 + h / 2 + up * 2.2), color="#8D97A5", width=9, layer=MAIN)
        for k in range(-4, 5):
            y = y0 + h / 2 + 0.5 * k
            r = 0.95 - 0.05 * abs(k)
            c.segment((mx - r, y), (mx + r, y), color="#8D97A5", width=7, layer=MAIN)
    rect(c, x0, y0, x0 + w, y0 + h, width=1.3, layer=MARK)
    words(c, x0 + w / 2, 0.98, "grey: solid, orange: the last liquid")
    at = plot(c, (7.6, 1.85, 12.9, 5.55), (0, 1), (0, 12), (0, 0.25, 0.5, 0.75, 1), (0, 4, 8, 12), "share that is solid", r"foreign kind in the liquid, \%")
    curve(c, at, lambda s: (1 - s) ** -0.8, 0, 0.955, colour=CERAMIC)
    c.segment(at(0, 1), at(1, 1), color=METAL, width=1.0, dash="dashed")
    for s, say in ((0.5, r"1.7 \%"), (0.9, r"6.3 \%")):
        u, v = at(s, (1 - s) ** -0.8)
        mark(c, u, v)
        words(c, u - 0.12, v + 0.28, say, pos="left")
    says(c, 13.35, 0.3, "drawn on the left, computed for k = 0.2 on the right")
