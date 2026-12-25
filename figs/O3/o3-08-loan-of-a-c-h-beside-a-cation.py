"""O3, Chapter 8, fig:kie-loan. A C-H bond beside an empty orbital, parallel to it and not parallel."""

import math

import numpy as np
from _o3_08 import FILL, GREY, LIGHT, atom, bent, bond, figure, frame, page, say, tint
def lobe(c, x, y, up, tall=1.05, wide=0.3, colour=GREY, dash="solid", fill=0.85):
    t = np.linspace(0, math.pi, 30)
    pts = [(x + s * wide * math.sin(a) ** 1.0 * math.sin(a / 2) ** 1.0, y + up * tall * (1 - math.cos(a)) / 2) for s, part in ((1, t), (-1, t[::-1])) for a in part]
    c.path(pts, color=colour, width=1.0, closed=True, fill=tint(colour, fill), layer=FILL, dash=dash)


@figure("o3-08-loan-of-a-c-h-beside-a-cation", size=(4.24, 2.1), aspect="auto", kind="orbital",
        alt="Two pictures of two joined carbon atoms, the right one with a plus and an empty orbital above and below. In the first the C-H bond of "
            "the left atom stands parallel to the orbital, and an arrow goes from the bond to the orbital. In the second the bond lies flat.")
def loan(c):
    page(c, 4.24, 2.1)
    for x, t in ((0.1, "parallel: a loan"), (5.5, "flat: no loan")):
        frame(c, x, 0.15, x + 5.15, 4.75)
        say(c, x + 2.57, 5.05, t)
    for x, stands in ((1.45, True), (6.95, False)):
        a, b = (x, 2.3), (x + 1.95, 2.3)
        lobe(c, b[0], b[1] + 0.22, 1, 1.45, 0.42)
        lobe(c, b[0], b[1] - 0.22, -1, 1.45, 0.42)
        atom(c, a, "C")
        c.text(b, "$\\mathrm{C}^{+}$")
        bond(c, a, b, a=0.24, b=0.3)
        bond(c, b, (b[0] + 1.0, b[1] + 0.3), "back", 0.32, 0)
        bond(c, b, (b[0] + 0.95, b[1] - 0.4), "front", 0.32, 0)
        h = (x, 3.95) if stands else (x - 0.95, 2.3)
        atom(c, h, "H", LIGHT)
        bond(c, a, h, a=0.24, b=0.26, colour=LIGHT)
        if stands:
            bond(c, a, (x - 0.85, 1.75), "front", 0.24, 0)
            bond(c, a, (x - 0.6, 1.45), "back", 0.24, 0)
            bent(c, (x + 0.12, 3.2), (b[0] - 0.42, 3.25), 0.35)
        else:
            bond(c, a, (x + 0.1, 3.4), a=0.24, b=0)
            bond(c, a, (x + 0.1, 1.2), a=0.24, b=0)
    say(c, 3.4, 4.3, "empty", "mutedtext")
