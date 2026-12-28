"""T6, Chapter 9, section 5. Where the metal is and where the work is done, from the surface to the inside."""

# names
import math

from _t6 import TUBE, block, curve, page, plot, says, simpson, tint, under, words
from _t6_09 import CLAY, METAL, REACH, same

from chb.figlib import FULL, figure
# end

H = 2.8


@figure("t6-09-eggshell", size=(FULL, H), kind="graph",
        alt="On the left a cut through a bead of 4 millimetres with metal only in an outer shell of 0.2 millimetres. On the right a graph against the depth below the surface, from 0 to 400 micrometres. The metal reaches down to 200 micrometres, a pale box. The rate falls from its full value at the surface to a third at 32 micrometres and to nearly nothing at 150.")
def way(c):
    page(c, FULL, H)
    c.circle((2.1, 4.2), 1.6, fill=METAL, color=METAL, width=0.8)
    c.circle((2.1, 4.2), 1.44, fill=tint(CLAY, 0.75), color=None, width=0)
    words(c, 2.1, 4.2, ["no metal", "here"])
    words(c, 2.1, 2.1, ["metal in the", "outer 0.2 mm"])
    at = plot(c, (6.0, 1.75, 12.7, 5.75), (0, 400), (0, 1), (0, 100, 200, 300, 400), (0, 0.5, 1), "depth below the surface in µm", "rate, as a share of that at the surface", grid=False)
    block(c, at, 0, 200, 1, METAL, share=0.86, width=0)
    f = lambda z: math.cosh((200 - z) / REACH) / math.cosh(200 / REACH) if z < 200 else 0
    under(c, at, f, 0, 200, TUBE, share=0.55)
    curve(c, at, f, 0, 200, colour=TUBE, width=2.4)
    same(simpson(f, 0, 100) / simpson(f, 0, 200), 0.96, 2)
    same(1 - 0.9 ** 3, 0.271, 3)
    words(c, *at(140, 0.72), "metal")
    words(c, *at(88, 0.3), "work", colour=TUBE)
    words(c, *at(300, 0.5), "no metal", colour="mutedtext")
    says(c, 13.35, 0.4, "model, for our bead")
