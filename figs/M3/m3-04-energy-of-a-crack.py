"""M3, Chapter 4, section 5. The cost of the new surface, the gain from the relaxed plate, and their sum, for a crack in glass."""

# names
import math

from _m3 import CRACK, GREY, METAL, PULL, RIGHT, curve, mark, page, plot, root, says, words
from _m3_04 import GLASS_E, GLASS_K

from chb.figlib import BACK, FULL, figure, tint
# end

H = 3.4


@figure("m3-04-energy-of-a-crack", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Energy in millijoules for each metre of thickness against the half length of a crack in micrometres, for glass that is pulled with 50 megapascals. The cost of the new surface is a straight line that rises. The gain is a parabola that falls below zero. Their sum rises, has a top of 0.58 at 72 micrometres, and falls after it. Left of the top the crack stays, right of it the crack runs.")
def energy(c):
    page(c, FULL, H)
    s, g = 50.0, GLASS_K**2 / GLASS_E * 1e6                # MPa and J/m2
    e = GLASS_E * 1e6
    at = plot(c, (1.7, 1.45, 12.6, 7.3), (0, 200), (-2.5, 3), (0, 50, 100, 150, 200), (-2, -1, 0, 1, 2, 3), "half length of the crack in µm", "energy in mJ for each metre of thickness", drop=0.8)

    def cost(a):
        return 2 * a * 1e-6 * g * 1e3

    def gain(a):
        return -math.pi * (a * 1e-6) ** 2 * (s * 1e6) ** 2 / e * 1e3

    top = GLASS_E * 1e6 * g / math.pi / (s * 1e6) ** 2 * 1e6
    c.segment(at(0, 0), at(200, 0), color=GREY, width=0.9)
    c.path([at(0, -2.5), at(top, -2.5), at(top, 3), at(0, 3)], closed=True, color=None, width=0, fill=tint(RIGHT, 0.92), layer=BACK)
    c.path([at(top, -2.5), at(200, -2.5), at(200, 3), at(top, 3)], closed=True, color=None, width=0, fill=tint(CRACK, 0.92), layer=BACK)
    curve(c, at, cost, 0, 185, colour=PULL)
    curve(c, at, gain, 0, root(lambda a: gain(a) + 2.5, 1, 200), colour=METAL)
    curve(c, at, lambda a: cost(a) + gain(a), 0, root(lambda a: cost(a) + gain(a) + 2.5, 100, 260) if cost(200) + gain(200) < -2.5 else 200, colour=CRACK, width=2.6)
    x, y = at(top, cost(top) + gain(top))
    mark(c, x, y, colour=CRACK, r=0.1)
    c.segment((x, y), at(top, -2.5), color=CRACK, width=1.0, dash="dotted")
    words(c, *at(114, 2.5), "cost: new surface", pos="left", colour=PULL)
    words(c, *at(69, -1.75), "gain: the plate relaxes", pos="left", colour=METAL)
    words(c, *at(118, 0.72), "sum", colour=CRACK, pos="right")
    words(c, *at(top + 2, -2.2), f"{top:.0f} µm", pos="right", colour=CRACK)
    words(c, *at(22, 1.6), ["here", "it stays"], colour=RIGHT, line=0.42)
    words(c, *at(172, 0.9), ["here", "it runs"], colour=CRACK, line=0.42)
    says(c, 13.35, 0.22, r"computed, for glass at 50 MPa, with 0.75 MPa\,m$^{1/2}$ and 70 GPa")
