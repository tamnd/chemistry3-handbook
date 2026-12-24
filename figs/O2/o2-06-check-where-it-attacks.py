"""O2, Chapter 6, fig:alp-check-attack. Three enolates, each with a partner, for the check questions of Section 6.4."""

from _o2 import page
from _o2_01 import S3 as S
from _o2_01 import middle, say, shape, tag
from _o2_06 import panel

from chb.figlib import FULL, figure

H = 2.3
P = [(-S, -0.5), (0, 0), (0, 1), (S, -0.5)]
RING = shape("enolate of cyclohexanone", "[O-]C1=CCCCC1", [(0, 2), (0, 1), (S, 0.5), (S, -0.5), (0, -1), (-S, -0.5), (-S, 0.5)])
ESTER = shape("enolate of ethyl acetate", "C=C([O-])OCC", [*P, (2 * S, 0), (3 * S, -0.5)])
DIONE = shape("enolate of pentane-2,4-dione", "CC([O-])=CC(=O)C", [(-2 * S, -0.5), (-S, 0), (-S, 1), (0, -0.5), (S, 0), (S, 1), (2 * S, -0.5)])
ETHYL = shape("bromoethane", "CCBr", [(-S, -0.25), (0, 0.25), (S, -0.25)])
METHYL = shape("bromomethane", "CBr", [(0, 0), (1.15, 0)])


@figure("o2-06-check-where-it-attacks", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three fields. A: the enolate of cyclohexanone and bromoethane. B: the enolate of ethyl acetate and bromomethane. C: the enolate of pentane-2,4-dione and bromomethane. Each enolate has its minus at oxygen.")
def pairs(c):
    page(c, FULL, H)
    for k, (letter, m, partner) in enumerate((("A", RING, ETHYL), ("B", ESTER, METHYL), ("C", DIONE, METHYL))):
        x = 0.05 + 4.5 * k
        panel(c, x, 0.1, x + 4.35, 5.7)
        tag(c, letter, x + 0.35, 5.3)
        middle(c, m, x + 2.2, 3.7, 0.72)
        say(c, x + 2.2, 1.85, "+", "mutedtext")
        middle(c, partner, x + 2.2, 0.95, 0.72, letters=(1,) if partner is METHYL else ())
