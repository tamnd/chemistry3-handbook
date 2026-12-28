"""T6, Chapter 9, opening. A bead in three views."""

# names
from _t6 import A, mol, page, panel, words
from _t6_09 import bead, crystal, level, pore

from chb.figlib import FULL, figure
# end

H = 2.95


@figure("t6-09-three-views-pellet", size=(FULL, H), kind="three-views",
        alt="Three views of a bead of catalyst. What you see: a round bead of 4 millimetres above a scale. What the molecules do: in a pore from the outside to the middle, violet A stands near the mouth and turns to ringed B at the walls, and no A comes to the middle. What the symbols say: the curve of A falls from the surface to the middle, and the working share is tanh phi over phi.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 7.35, "What you see")
    bead(c, 2.25, 4.3, 1.25, spots=60)
    c.segment((1.0, 2.55), (3.5, 2.55), width=1.2)
    for i in range(5):
        c.segment((1.0 + 0.625 * i, 2.45), (1.0 + 0.625 * i, 2.68), width=1.0)
    words(c, 2.25, 2.1, "4 mm")
    words(c, 2.25, 0.75, ["A dry, dull bead.", "Nothing seems to happen."])
    panel(c, 4.55, 0.1, 8.95, 7.35, "What the molecules do")
    pore(c, [(4.95, 5.9), (5.6, 5.0), (6.2, 5.2), (6.7, 4.2), (7.4, 4.35), (7.8, 3.1), (8.5, 2.7)], 0.62)
    for x, y in ((5.0, 6.35), (5.45, 6.3), (5.05, 5.75), (5.35, 5.35), (5.95, 5.12), (6.4, 4.8)):
        mol(c, x, y, "A", 0.1)
    for x, y in ((5.62, 5.02), (6.15, 5.3), (6.55, 4.45), (5.75, 6.3)):
        mol(c, x, y, "B", 0.1)
    for x, y in ((5.2, 5.95), (6.25, 4.75), (6.95, 4.55), (7.35, 3.6), (8.0, 3.22)):
        crystal(c, x, y, 0.09)
    words(c, 6.15, 6.35, "outside", colour="mutedtext", pos="right", gap=0)
    words(c, 7.9, 2.35, "to the middle", colour="mutedtext", pos="left", gap=0)
    words(c, 6.75, 0.75, ["A wanders in, and most", "of it reacts on the way."])
    panel(c, 9.1, 0.1, 13.35, 7.35, "What the symbols say")
    x0, y0, x1, y1 = 9.7, 3.6, 12.8, 6.2
    c.path([(x0, y1 + 0.2), (x0, y0), (x1 + 0.2, y0)], width=1.0)
    c.path([(x0 + (x1 - x0) * i / 40, y0 + (y1 - y0) * level(3, i / 40)) for i in range(41)], color=A, width=2.2)
    words(c, 9.95, 6.35, "$c$")
    words(c, x0, y0 - 0.32, "middle", pos="right", gap=0)
    words(c, x1, y0 - 0.32, "surface", pos="left", gap=0)
    words(c, 11.2, 2.25, r"$\eta_\mathrm{eff} = \dfrac{\tanh\varphi}{\varphi}$")
    words(c, 11.2, 0.75, ["One number says", "how much of it works."])
