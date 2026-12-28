"""T6, Chapter 10, section 2. The film around a bead: thin in front, thick behind."""

# names
import math

from _t6 import LINE, TANK, page, says, soft, tint, words
from _t6_10 import FILM

from chb.figlib import FILL, FULL, figure
# end

H = 2.9


@figure("t6-10-around-a-bead", size=(FULL, H), kind="drawing",
        alt="A bead in a stream from the left. A grey film lies around it. It is thin at the front and gets thicker on the way round. Behind the bead two slow whirls turn, and there the film is thickest.")
def way(c):
    page(c, FULL, H)
    x, y, r = 6.2, 3.85, 1.3
    outer = []
    for k in range(121):
        a = math.pi - 2 * math.pi * k / 120
        s = abs(math.pi - a) if a >= 0 else abs(math.pi + a)
        t = 0.14 + 0.13 * s ** 1.6 * (1 if s < 1.9 else 1 + 0.35 * (s - 1.9))
        outer.append((x + (r + t) * math.cos(a), y + (r + t) * math.sin(a)))
    c.path(outer, closed=True, color=FILM, width=1.0, fill=tint(FILM, 0.7), layer=FILL)
    c.circle((x, y), r, fill=tint(LINE, 0.45), color=LINE, width=1.4)
    for s in (-1, 1):
        for d in (0.35, 1.0, 1.75):
            h = 0.55 * d
            pts = [(0.6, y + s * h), (2.8, y + s * h), (4.5, y + s * (0.6 + 0.5 * d)), (5.3, y + s * (1.38 + 0.38 * d)), (6.5, y + s * (1.8 + 0.3 * d)), (8.6, y + s * (1.4 + 0.34 * d)), (12.6, y + s * (0.95 + 0.42 * d))]
            c.path(soft(pts), color=TANK, width=1.3, arrow="->")
        c.path([(8.95 + 0.55 * math.cos(a), y + s * (0.42 + 0.3 * math.sin(a))) for a in [2.8 - 0.21 * k for k in range(26)]], color=TANK, width=1.0, arrow="->")
    words(c, 2.0, 0.75, ["in front: thin film"])
    words(c, 9.9, 0.75, ["behind: thick film, slow whirls"])
    says(c, 13.35, 7.0, "drawn, not to scale")
