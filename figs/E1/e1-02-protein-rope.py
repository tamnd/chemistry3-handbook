"""E1, Chapter 2, fig:hai-protein. A piece of a protein chain with a plus group, a minus group and a sulfur group."""

import math
from dataclasses import replace

from _e1 import MINUS, PLUS, page
from _e1_02 import STRUT, SULFUR, tint

from chb.figlib import FILL, FULL, figure
from chb.figlib import molecules as mo

PIECE = mo.structure("structures/protein-piece-lys-glu-cys.yaml")
A = math.radians(19.8)
PIECE = replace(PIECE, xy=[(x * math.cos(A) - y * math.sin(A), x * math.sin(A) + y * math.cos(A)) for x, y in PIECE.xy])          # the chain lies level
CHAIN = (1, 3, 4, 10, 12, 13, 19, 21, 22, 25, 27)       # the atoms of the chain itself


@figure("e1-02-protein-rope", size=(FULL, 2.55), kind="structure",
        alt="A formula of a chain that goes on at both ends, on a grey band. Three groups hang from it: a long one that ends in nitrogen with a plus, one that "
            "ends in two oxygen atoms with a minus, and a short one with sulfur.")
def protein(c):
    page(c, FULL, 2.55)
    at = mo.skeletal(c, PIECE, at=(4.1, 5.0), bond=0.6).at
    spots = [(float(x), float(y)) for x, y in at]
    y = [spots[i][1] for i in CHAIN]
    c.rounded_rect(spots[0][0] - 0.9, min(y) - 0.2, spots[28][0] + 0.9, max(y) + 0.22, 0.3, color=None, fill=tint("ink", 0.88), layer=FILL)
    for (x, h), colour in ((spots[9], PLUS), ((spots[17][0] / 2 + spots[18][0] / 2, spots[17][1] / 2 + spots[18][1] / 2), MINUS), (spots[24], SULFUR)):
        c.circle((x, h), 0.62, color=None, fill=tint(colour, 0.75), layer=FILL)
    c.text((spots[9][0] + 0.75, spots[9][1]), STRUT + "lysine: a plus", pos="right", gap=0, color=PLUS)
    c.text((spots[18][0] + 0.55, spots[17][1] - 0.05), STRUT + "glutamic acid: a minus", pos="right", gap=0, color=MINUS)
    c.text((spots[24][0] - 0.75, spots[24][1] + 0.25), STRUT + "cysteine: sulfur", pos="left", gap=0, color=SULFUR)
