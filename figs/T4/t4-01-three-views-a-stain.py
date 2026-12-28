"""T4, Chapter 1, opening. The purple colour in three views."""

import math

from _t4_01 import FILL, FULL, MAUVE, NITROGEN, WOOD, cloth, corners, figure, page, panel, ring, tint, words

COLOURS = "real"
H = 2.7


def dye(c, x, y, turn, r=0.17):
    """A dye molecule as an idea: four rings in a chain, joined by nitrogen atoms."""
    u, v = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    for k in range(4):
        s = (k - 1.5) * 0.46
        c.path(corners(x + s * u, y + s * v, r), closed=True, color="ink", width=0.7, fill=tint(MAUVE, 0.25))
    for k in range(3):
        s = (k - 1) * 0.46
        c.circle((x + s * u, y + s * v), 0.075, color=None, width=0, fill=NITROGEN)


@figure("t4-01-three-views-a-stain", size=(FULL, H), kind="three-views",
        alt="Three views of the colour. What you see: a violet silk cloth in folds. What the molecules do: flat dye molecules, each drawn as four rings in a chain, sit on a fibre, and some still swim beside it. What the symbols say: a benzene ring with a group N H 2, which is aniline.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 6.75, "What you see")
    cloth(c, 0.95, 1.75, 2.6, 4.0)
    words(c, 2.25, 0.75, ["A violet that stays", "in the light."])
    panel(c, 4.55, 0.1, 8.95, 6.75, "What the molecules do")
    c.path([(4.65, 1.5), (4.65, 3.3), (8.85, 4.3), (8.85, 2.5)], closed=True, color=WOOD, width=1.0, fill=tint(WOOD, 0.72), layer=FILL)
    words(c, 6.75, 2.45, "fibre of silk")
    for x, y, t in ((5.7, 3.79, 13), (7.75, 4.28, 13), (5.75, 5.25, -28), (7.75, 5.4, 25)):
        dye(c, x, y, t)
    words(c, 6.75, 0.75, ["They sit on the fibre", "and hold on."])
    panel(c, 9.1, 0.1, 13.35, 6.75, "What the symbols say")
    ring(c, 11.2, 3.6, 0.85, groups=[(0, r"$\mathrm{NH_2}$")], width=1.4, group=NITROGEN)
    words(c, 11.2, 1.95, "aniline")
    words(c, 11.2, 0.75, ["A ring and a nitrogen", "atom: one piece."])
