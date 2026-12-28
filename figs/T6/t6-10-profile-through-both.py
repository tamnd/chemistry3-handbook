"""T6, Chapter 10, section 3. The concentration through the film and into the bead."""

# names
import math

from _t6 import A, GREY, LINE, curve, mark, page, plot, rect, says, tint, words
from _t6_10 import D_WATER, PORE, REACT, bead, water

from chb.figlib import BACK, FULL, figure
# end

H = 3.2


@figure("t6-10-profile-through-both", size=(FULL, H), kind="graph",
        alt="The concentration against the distance from the surface of a bead of 4 millimetres. In the film, 0.033 millimetre thick and drawn wider, it falls from 1 to 0.49. In the bead it falls to nearly nothing within 0.15 millimetre. The film has its own scale.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.6, 11.9, 6.8), (-3.0, 5.0), (0, 1.1), (), (0, 0.5, 1.0), "", "concentration, stream = 1")
    x0, y0 = at(-2, 0)
    x1, y1 = at(0, 1.1)
    x2 = at(5, 0)[0]
    water(c, x0, y0, x1, y1, share=0.85, colour=GREY)
    rect(c, x1, y0, x2, y1, colour=None, width=0, fill=tint(PORE, 0.86), layer=BACK)
    c.segment((x1, y0), (x1, y1), color=LINE, width=1.4)
    film, pore, react = bead(0.004)
    low = (pore + react) / (film + pore + react)
    R, m = 0.002, math.sqrt(1.0 / D_WATER)


    def inside(z):
        """z is the depth in tenths of a millimetre."""
        r = R - z * 1e-4
        return low * R / r * math.sinh(m * r) / math.sinh(m * R)


    c.path([at(-3, 1), at(-2, 1), at(0, low)], color=A, width=2.6)
    curve(c, at, inside, 0, 5, colour=A, width=2.6)
    mark(c, *at(0, low), REACT, r=0.09)
    words(c, *at(0.25, low + 0.05), "0.49 at the surface", pos="right")
    for z in (0, 1, 2, 3, 4, 5):
        words(c, at(z, 0)[0], 1.25, str(0.1 * z)[:3] if z else "0", colour="mutedtext")
    words(c, at(2.5, 0)[0], 0.75, "depth in the bead, mm", colour="mutedtext")
    words(c, at(-1, 0)[0], 1.25, "film, 0.033 mm", colour="mutedtext")
    words(c, at(-2.5, 0)[0], 1.25, "stream", colour="mutedtext")
    words(c, at(3.4, 0)[0], 3.4, ["no A in here,", "down to the middle at 2 mm"], colour="mutedtext")
    says(c, 13.35, 0.3, "computed, the film drawn wider")
