"""O2, Chapter 6, fig:alp-check-same. Four pairs for the check questions of Section 6.2."""

from _o2 import page
from _o2_01 import S3 as S
from _o2_01 import middle, say, shape, tag
from _o2_06 import panel

from chb.figlib import FULL, figure

H = 2.7
P = [(-S, -0.5), (0, 0), (0, 1), (S, -0.5)]
Q = [(-2 * S, -0.5), (-S, 0), (-S, 1), (0, -0.5), (S, 0), (S, 1), (2 * S, -0.5)]
PAIRS = (("A", shape("ion 1", "CC(=O)[O-]", P), shape("ion 2", "CC([O-])=O", P), 0.72),
         ("B", shape("propanone", "CC(=O)C", P), shape("enol", "C=C(O)C", P), 0.72),
         ("C", shape("propanone", "CC(=O)C", P), shape("propanal", "CCC=O", [(-1.5 * S, -0.25), (-0.5 * S, 0.25), (0.5 * S, -0.25), (1.5 * S, 0.25)]), 0.72),
         ("D", shape("ion 3", "CC([O-])=CC(=O)C", Q), shape("ion 4", "CC(=O)C=C([O-])C", Q), 0.6))


@figure("o2-06-check-same-or-different", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four fields with two drawings each and a question mark between them. A: a methyl group with C=O and O minus, the double bond once up and once to the right. B: acetone, and the same skeleton with C=C and OH. "
            "C: acetone, and a chain of three carbon atoms with CHO at the end. D: a chain of five carbon atoms with two oxygen atoms, the minus once on the left one and once on the right one.")
def pairs(c):
    page(c, FULL, H)
    for k, (letter, one, two, bond) in enumerate(PAIRS):
        x, y = 0.05 + 6.75 * (k % 2), 3.5 - 3.45 * (k // 2)
        panel(c, x, y, x + 6.6, y + 3.3)
        tag(c, letter, x + 0.35, y + 2.9)
        for m, dx in ((one, 1.85), (two, 4.95)):
            middle(c, m, x + dx, y + 1.55, bond)
        say(c, x + 3.4, y + 1.55, "?", "mutedtext")
