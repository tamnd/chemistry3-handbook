"""E1, Chapter 6, fig:pan-coat. Two chains of 16 carbon atoms, one in hydrogen and one in fluorine, all atoms in full size."""

import math

from _e1 import page
from _e1_06_chain import RADIUS, molecule

from chb.figlib import FILL, FULL, MARK, figure, tint

COLOURS = "real"
PAINT = {"H": "#FFFFFF", "C": "#43474D", "F": "#B9DF8D"}
EDGE = {"H": "#8B8F96", "C": "#1F2226", "F": "#4C7A12"}
SCALE, SPIN = 0.34, math.radians(28)


def paint(c, atoms, at, end=False):
    """All atoms from far to near, seen from the side, or along the chain. The chain is turned a little around its own axis."""
    co, si = math.cos(SPIN), math.sin(SPIN)
    atoms = [(s, x, co * y - si * z, si * y + co * z) for s, x, y, z in atoms]
    seen = [(-x, y, z, s) if end else (z, x, y, s) for s, x, y, z in atoms]
    for deep, u, v, s in sorted(seen):
        if end:
            u, v = v, u
        p, r = (at[0] + SCALE * u, at[1] + SCALE * v), SCALE * RADIUS[s]
        c.circle(p, r, fill=PAINT[s], color=EDGE[s], width=0.6, layer=FILL)
        c.circle((p[0] - 0.3 * r, p[1] + 0.32 * r), 0.2 * r, fill=tint(PAINT[s], 0.6), color=None, layer=FILL)


@figure("e1-06-chain-in-fluorine", size=(FULL, 2.3), kind="structure",
        alt="Two long molecules made of balls that touch, each from the side at the left and from one end at the right. Above, white balls of hydrogen cover "
            "a straight chain of dark carbon atoms, and the carbon shows between them. Below, larger pale green balls of fluorine cover the chain, and their "
            "rows run around it as a slow screw. From the end the lower one is round and the upper one is narrower.")
def coats(c):
    page(c, FULL, 2.3)
    for y, coat, words in ((4.15, "H", "a coat of hydrogen"), (1.3, "F", "a coat of fluorine")):
        atoms = molecule(coat)
        paint(c, atoms, (4.55, y), False)
        paint(c, atoms, (11.0, y), True)
        c.text((4.55, y + 1.42), words + ", from the side", pos="center")
        c.text((11.0, y + 1.42), "from the end", pos="center")
