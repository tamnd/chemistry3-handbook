"""O3, Chapter 8, fig:kie-opens. Four neighbours and a stiff bend, three neighbours and a soft bend."""

import math

import numpy as np
from _o3_08 import FILL, FULL, GREY, LIGHT, OUT, atom, bond, figure, frame, lines, page, say, tint
def swing(c, m, r, a0, a1, colour):
    pts = [(m[0] + r * math.cos(t), m[1] + r * math.sin(t)) for t in np.linspace(a0, a1, 24)]
    c.path(pts, color=colour, width=1.2, arrow="<->")


@figure("o3-08-carbon-opens", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="On the left a carbon atom with four neighbours: the hydrogen atom has a small room to swing, with 1,350 per centimetre. On the right a "
            "carbon atom with three neighbours in one plane: the hydrogen atom swings far up and down, with 800 per centimetre.")
def opens(c):
    page(c, FULL, 2.3)
    for x, t in ((0.1, "four neighbours: crowded"), (7.45, "three neighbours: room above and below")):
        frame(c, x, 0.2, x + 5.9, 5.1)
        say(c, x + 2.95, 5.45, t)
    m = (2.75, 2.75)
    atom(c, m, "C")
    for q, kind, t, ink in (((2.35, 4.2), "plain", "X", OUT), ((1.35, 2.2), "plain", "R", "ink"), ((2.3, 1.4), "front", "R", "ink"),
                            ((4.25, 2.35), "back", "H", LIGHT)):
        atom(c, q, t, ink)
        bond(c, m, q, kind, 0.24, 0.26)
    swing(c, m, 2.0, -0.42, -0.1, LIGHT)
    lines(c, 3.05, 0.65, ["stiff bend: 1,350 cm$^{-1}$"], "mutedtext")
    c.arrow((6.15, 2.75), (7.3, 2.75), width=1.2)
    c.text((6.7, 2.75), "$-\\,\\mathrm{X}$", pos="above", color=OUT, gap=4)
    m = (10.0, 2.75)
    c.polygon([(8.0, 2.05), (11.4, 2.05), (12.5, 3.45), (9.1, 3.45)], fill=tint(GREY, 0.88), color=None, layer=FILL)
    c.text((m[0], m[1]), "$\\mathrm{C}^{+}$")
    for q, kind, t, ink in (((8.75, 3.2), "back", "R", "ink"), ((8.75, 2.25), "front", "R", "ink"), ((11.6, 2.75), "plain", "H", LIGHT)):
        atom(c, q, t, ink)
        bond(c, m, q, kind, 0.32, 0.26)
    swing(c, m, 2.05, 0.2, 0.75, LIGHT)
    swing(c, m, 2.05, -0.75, -0.2, LIGHT)
    lines(c, 10.4, 0.65, ["soft bend: 800 cm$^{-1}$"], "mutedtext")
