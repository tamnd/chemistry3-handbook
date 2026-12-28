"""T3, Chapter 4, fig:svt-forces. Three pairs of molecules, one for each kind of pull."""

import math

from _t3 import ENERGY, GREY, WATER, page, tint, words

from chb.figlib import figure


@figure("t3-04-forces-behind-the-axes", size=(5.3, 2.9), kind="particles",
     alt="Three panels. Moving clouds: two long molecules side by side, the cloud of each is a little thicker on one side. Charged ends: two molecules with a plus end and a minus end, the plus end of one faces the minus end of the other. Hydrogen bond: the hydrogen atom of an OH group points at the oxygen atom of the next molecule. Dotted lines show the pulls, and they get thicker from left to right.")
def forces(c):
    page(c, 5.3, 2.9)
    for x, name, sign, who in ((2.3, "moving clouds", "$\\delta_\\mathrm{D}$", "in every liquid"), (6.73, "charged ends", "$\\delta_\\mathrm{P}$", "in some liquids"), (11.16, "hydrogen bond", "$\\delta_\\mathrm{H}$", "much in few liquids")):
        words(c, x, 6.95, name)
        c.text((x, 1.35), sign, size="large")
        words(c, x, 0.65, who, colour="mutedtext")
    for x in (4.52, 8.95):
        c.segment((x, 0.5), (x, 7.0), color="light", width=0.8)

    def oval(x, y, a, b, **kw):
        c.polygon([(x + a * math.cos(t), y + b * math.sin(t)) for t in [2 * math.pi * i / 60 for i in range(60)]], **kw)

    x = 2.3
    for y in (5.0, 3.0):
        oval(x, y, 1.75, 0.62, fill=tint(GREY, 0.85), color=GREY, width=0.8)
        oval(x, y + 0.27, 1.35, 0.28, fill=tint(GREY, 0.6), color=None)
        c.path([(x - 1.25 + 0.5 * k, y - 0.12 + 0.24 * (k % 2)) for k in range(6)], color="ink", width=1.6)
    for k in (-1.0, 0.0, 1.0):
        c.segment((x + k, 4.32), (x + k, 3.68), color="ink", width=0.9, dash="dotted")
    x = 6.73
    for y, s in ((5.0, 1), (3.0, -1)):
        oval(x, y, 1.5, 0.62, fill=tint(GREY, 0.85), color=GREY, width=0.8)
        for k, sign, ink in ((-0.95 * s, "+", WATER), (0.95 * s, "−", ENERGY)):
            c.circle((x + k, y), 0.3, fill=tint(ink, 0.55), color=ink, width=0.8)
            c.text((x + k, y), sign)
    for k in (-0.95, 0.95):
        c.segment((x + k, 4.62), (x + k, 3.38), color="ink", width=1.4, dash="dotted")
    x = 11.16
    for y in (5.0, 3.0):
        c.segment((x - 0.25, y), (x + 1.0, y + 0.35), color="ink", width=2.0)
        c.segment((x - 0.25, y), (x - 0.25, y - 0.85), color="ink", width=2.0)
        c.circle((x + 1.0, y + 0.35), 0.4, fill=tint("#43474D", 0.35), color="#43474D", width=0.8)
        c.circle((x - 0.25, y), 0.38, fill=tint("#C30503", 0.45), color="#C30503", width=0.8)
        c.circle((x - 0.25, y - 0.85), 0.24, fill="white", color="ink", width=0.8)
        for t, u, v in (("O", -0.25, 0), ("H", -0.25, -0.85), ("C", 1.0, 0.35)):
            c.text((x + u, y + v), t, size="small")
    c.segment((x - 0.25, 3.88), (x - 0.25, 3.4), color="ink", width=2.2, dash="dotted")
