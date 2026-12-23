"""E1, Chapter 14, fig:day-gives-takes. Vitamin C before and after, with the two places marked, and iodine."""

from _e1 import page
from _e1_14 import say

from chb.figlib import FULL, figure
from chb.figlib import molecules as mol

VITAMIN = mol.structure("structures/ascorbic-acid.yaml")
AFTER = mol.structure("structures/dehydroascorbic-acid.yaml")


@figure("e1-14-vitamin-gives-iodine-takes", size=(FULL, 1.95), kind="structure",
        alt="The formula of vitamin C, a ring of four carbons and one oxygen with a side chain, plus an iodine molecule. An arrow leads to the changed form, in "
            "which the two OH groups at the double bond of the ring have become C=O, plus two H+ and two iodide ions.")
def vitamin_gives(c):
    page(c, FULL, 1.95)
    mol.skeletal(c, VITAMIN, at=(1.1, 2.7), bond=0.7, highlight=[9, 10])
    c.label((4.95, 2.7), r"+\;\mathrm{I_2}", pos="center")
    c.arrow((5.5, 2.7), (6.4, 2.7), width=1.1)
    mol.skeletal(c, AFTER, at=(7.5, 2.7), bond=0.7, highlight=[5, 7])
    c.label((12.15, 2.7), r"+\;\mathrm{2\,H^+} + \mathrm{2\,I^-}", pos="center")
    say(c, 2.5, 0.45, "vitamin C (ascorbic acid)")
    say(c, 8.9, 0.45, "the changed form (dehydroascorbic acid)")
