"""O3, Chapter 11, fig:ipr-three-kinds-of-pairs. The three stops of a pair of ions."""

from _o3_11 import STRUT, page, pair_of_ions
from chb.figlib import FULL, figure


@figure("o3-11-three-kinds-of-pairs", size=(FULL, 2.1), kind="drawing",
        alt="Three drawings with a cation and an anion. Contact pair: the two touch. Separated pair: a layer of solvent is between them. Free ions: they are far apart, and each one has solvent all round it. Under them stands which side of the cation is open.")
def views(c):
    page(c, FULL, 2.1)
    for x, kind, t, says in ((1.6, "contact", "contact pair", "one side is taken"), (5.0, "solvent", "separated pair", "solvent on that side"), (10.25, "free", "free ions", "open from all sides")):
        pair_of_ions(c, x, 2.75, kind, 0.48)
        c.text((x, 4.65), STRUT + rf"\textbf{{{t}}}")
        c.text((x, 0.75), STRUT + says, color="mutedtext")
    for x in (3.0, 7.0):
        c.segment((x, 0.6), (x, 4.8), color="muted", width=0.6)
