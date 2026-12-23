"""B1, Chapter 3, fig:ami-charged. The four charged side chains, with a cloud over the atoms that share the charge."""

from _b1 import STRUT, badge, page
from _b1_03 import WORDS, amino

from chb.figlib import FULL, figure

ROWS = {"Asp": (1.0, (3, 4)), "Glu": (3.95, (4, 5)), "Lys": (7.1, (5,)), "Arg": (10.4, (4, 5, 6, 7))}


@figure("b1-03-charged-ones", size=(FULL, 2.1), kind="structure",
        alt="The four charged side chains at pH 7. Aspartate and glutamate have a cloud in the colour of minus over the two oxygen atoms. "
            "Lysine has a small cloud in the colour of plus over its one nitrogen atom. Arginine has a large cloud over three nitrogen atoms "
            "and the carbon atom between them.")
def draw(c):
    page(c, FULL, 2.1)
    for n, (x, cloud) in ROWS.items():
        amino(c, n, x, 0.95, b=0.62, common=False, cloud=cloud, width=1.2)
        kind = "minus" if n in ("Asp", "Glu") else "plus"
        badge(c, kind, x - 0.35, 0.35, 0.17)
        c.text((x - 0.18, 0.35), STRUT + WORDS[n], pos="right", gap=3)
