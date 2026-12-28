"""T2, Chapter 5, fig:cnv-three-fluxes-one-pipe. One wall and one set of eddies, with push, heat and molecules."""

from _t2 import HEAT, MOLECULES, MOMENTUM, STILL, WATER, flux, hatch, words
from _t2_05 import BACK, FILL, eddy, page, rect, stream

from chb.figlib import FULL, figure

PANELS = (("push", "momentum", MOMENTUM, ["fast above, at rest below"], "friction $\\tau_\\mathrm s$", -1),
          ("heat", "heat", HEAT, ["cool above, warm below"], "heat flux $J_q$", 1),
          ("molecules", "molecules", MOLECULES, ["little above, much below"], "molar flux $J$", 1))


@figure("t2-05-three-fluxes-one-pipe", size=(FULL, 2.8), kind="three-views",
        alt="Three equal panels with a wall at the bottom, a quiet stripe above it and the same three eddies. In the first the arrow goes "
            "down into the wall, plain. In the second a wavy arrow goes up, and in the third an arrow of dots goes up.")
def views(c):
    page(c, FULL, 2.8)
    for i, (name, kind, ink, says_, unit, way) in enumerate(PANELS):
        x, y, w = 0.3 + 4.45 * i, 1.7, 3.95
        rect(c, x, y, x + w, y + 3.6, colour=None, fill=WATER, k=0.9, width=0, layer=BACK)
        hatch(c, x, y - 0.3, x + w, y)
        rect(c, x, y, x + w, y + 0.45, colour=None, fill=STILL, k=0.75, width=0, layer=FILL)
        for j in range(3):
            eddy(c, x + 0.75 + 1.2 * j, y + 1.75, 0.55, turn=-1, start=2 + j, width=0.9)
        stream(c, (x + 0.3, y + 3.1), (x + w - 0.3, y + 3.1), width=1.5)
        for a in (0.75, 1.97, 3.2):
            p, q = (x + a, y + 0.02), (x + a, y + 0.95)
            flux(c, *((p, q) if way > 0 else (q, p)), kind, width=1.7)
        words(c, x + w / 2, 6.55, name, colour=ink)
        words(c, x + w / 2, 5.85, says_)
        words(c, x + w / 2, 0.8, unit, colour=ink)
