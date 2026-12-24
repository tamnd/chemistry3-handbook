"""O2, Chapter 6, fig:alp-co2. 3-Oxobutanoic acid loses carbon dioxide through a ring of six atoms."""

from _o2 import page
from _o2_01 import S3 as S
from _o2_01 import frame, middle, say, shape

from chb.figlib import FULL, figure, molecules

H = 1.95
M = molecules.mechanism("mechanisms/oxobutanoic-acid-loses-co2.yaml")
ACETONE = shape("propanone", "CC(=O)C", [(-S, -0.5), (0, 0), (0, 1), (S, -0.5)])


@figure("o2-06-co2-goes-out", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="First 3-oxobutanoic acid folded into a ring of six atoms, with the H atom of the acid at the ketone oxygen. Three arrows: from C=O to the H atom, from the O-H bond to the C-O bond, and from the C-C bond to the bond beside it. "
            "Then the enol of acetone and a molecule of CO2. Last acetone.")
def out(c):
    page(c, FULL, H)
    y, x = 2.6, 0.3
    _, e = frame(c, M, 1, x, y, pin=2, bond=0.95, letters=(5,))
    say(c, (x + e) / 2, 0.4, "a ring of six", "mutedtext")
    molecules.reaction_arrow(c, (e + 0.3, y + 0.1), "->", 0.9)
    x = e + 1.5
    _, e = frame(c, M, 2, x, y, pin=2, bond=0.95, letters=(5,))
    say(c, (x + e) / 2, 0.4, r"enol and \(\mathrm{CO_2}\)", "mutedtext")
    molecules.reaction_arrow(c, (e + 0.3, y + 0.1), "<=>", 0.9)
    middle(c, ACETONE, 12.1, y + 0.2, 0.95)
    say(c, 12.1, 0.4, "acetone", "mutedtext")
