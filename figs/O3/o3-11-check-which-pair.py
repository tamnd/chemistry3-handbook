"""O3, Chapter 11, fig:ipr-check-which-pair. Three snapshots for the reader."""

from _o3_11 import page, pair_of_ions
from chb.figlib import FULL, figure


@figure("o3-11-check-which-pair", size=(FULL, 1.9), kind="drawing",
        alt="Three snapshots with the numbers 1 to 3. In the first the cation and the anion touch. In the second they are far apart, each with small discs of solvent all round. In the third a layer of small discs is between them.")
def views(c):
    page(c, FULL, 1.9)
    for x, kind, n in ((1.6, "contact", 1), (6.25, "free", 2), (11.5, "solvent", 3)):
        pair_of_ions(c, x, 2.1, kind, 0.48)
        c.text((x, 4.3), rf"\textbf{{{n}}}")
    for x in (3.0, 9.5):
        c.segment((x, 0.4), (x, 4.5), color="muted", width=0.6)
