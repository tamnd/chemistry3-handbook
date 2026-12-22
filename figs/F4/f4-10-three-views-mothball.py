"""F4, Chapter 10, fig:rin-mothball. A mothball, the molecules in it and the formula."""

import math

from chb.figlib import FULL, figure, molecules, style
from chb.figlib import chem as ch

from _f4_ring import locants, molecule, straight
from _f4_skel import sticks

COLOURS = "real"
W, H = 4.1, 4.2
MOL = molecules.structure("structures/1-4-dichlorobenzene.yaml")
assert MOL.formula == "C6H4Cl2"


@figure("f4-10-three-views-mothball", size=(FULL, 2.2), panels=3, kind="three-views",
        alt="Three views of a mothball. What you see: a coat hanger on a rail and three white balls in a small bag that hangs from it. What the "
            "particles do: a model of a flat molecule with six carbon atoms in a ring and two chlorine atoms at opposite ends, and three of "
            "these molecules from the edge, one above the other. What the symbols say: a hexagon with Cl at places 1 and 4.")
def three_views_mothball(see, do, symbols):
    ch.three_views(see, do, symbols, frame=False)
    for c in (see, do, symbols):
        c.view(0, W, 0, H)
        c.path([(0, 0), (W, 0), (W, H), (0, H)], color="light", width=style.AXIS, closed=True, layer=0)
    see.segment((0.2, 3.85), (3.9, 3.85), color="#94A3B8", width=3.2)
    see.path([(2.18, 3.72), (2.28, 3.95), (2.05, 4.03), (1.86, 3.86), (2.05, 3.62), (2.05, 3.4)], width=1.3)
    see.path([(2.05, 3.4), (3.55, 2.72), (0.55, 2.72)], closed=True, width=1.3)
    see.segment((2.05, 2.72), (2.05, 2.35), color="muted", width=0.8)
    see.path([(2.05, 2.35), (1.4, 1.95), (1.15, 1.2), (1.35, 0.85), (2.75, 0.85), (2.95, 1.2), (2.7, 1.95)], closed=True, fill="#F1F5F9",
             color="#94A3B8", width=0.8)
    for x, y in ((1.68, 1.2), (2.42, 1.2), (2.05, 1.72)):
        see.path([(x + 0.34 * math.cos(math.radians(t)), y + 0.34 * math.sin(math.radians(t))) for t in range(0, 360, 8)], closed=True,
                 fill="white", color="#64748B", width=0.9)
    see.text((W / 2, 0.42), "white and solid", color="mutedtext")
    sticks(do, MOL, (W / 2, 3.05), scale=0.36)
    for k in range(3):
        sticks(do, MOL, (W / 2 + 0.16 * (k - 1), 0.98 + 0.5 * k), scale=0.36, tilt=90)
    do.text((W / 2, 0.42), "flat, seen two ways", color="mutedtext")
    ring = [n for n in range(1, 9) if MOL.atoms[n - 1].symbol == "C"]
    d = molecule(symbols, straight(MOL, 1, 6, -90), (W / 2, 2.5), bond=0.66, around=ring)
    locants(symbols, d, {2: "1", 5: "4"}, inside=0.32)
    symbols.text((W / 2, 0.42), "chlorine at 1 and 4", color="mutedtext")
