"""E1, Chapter 2, fig:hai-silicone. A short piece of dimethicone in two dimensions."""

from _e1 import page
from _e1_02 import STRUT

from chb.figlib import FULL, figure
from chb.figlib import molecules as mo

PIECE = mo.structure("structures/dodecamethylpentasiloxane.yaml")


@figure("e1-02-silicone-coat", size=(FULL, 2.05), kind="structure",
        alt="A chain in which silicon and oxygen atoms take turns, five silicon and four oxygen. Each silicon has two groups with one carbon, and the two at the ends "
            "have three.")
def silicone(c):
    page(c, FULL, 2.05)
    mo.skeletal(c, PIECE, at=(3.0, 2.7), bond=0.85)
    c.text((6.7, 0.35), STRUT + "silicon and oxygen take turns", color="mutedtext")
