"""E1, Chapter 2, fig:hai-protein. A piece of a protein chain with a plus group, a minus group and a sulfur group."""

from _e1 import MINUS, PLUS, page
from _e1_02 import STRUT, SULFUR, tint

from chb.figlib import FILL, FULL, figure
from chb.figlib import molecules as mo

PIECE = mo.structure("structures/protein-piece-lys-glu-cys.yaml")


@figure("e1-02-protein-rope", size=(FULL, 2.9), kind="structure",
        alt="A formula of a chain that goes on at both ends, on a grey band. Three groups hang from it: a long one that ends in nitrogen with a plus, one that ends in two oxygen "
            "atoms with a minus, and a short one with sulfur.")
def protein(c):
    page(c, FULL, 2.9)
    d = mo.skeletal(c, PIECE, at=(6.2, 4.0), bond=0.62, h=(), letters=())
    print([(i, a.symbol, round(p[0], 2), round(p[1], 2)) for i, (a, p) in enumerate(zip(PIECE.atoms, d.at, strict=True))])
    _ = FILL, MINUS, PLUS, STRUT, SULFUR, tint
