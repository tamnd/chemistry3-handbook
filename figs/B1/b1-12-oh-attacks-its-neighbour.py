"""B1, Chapter 12, fig:dna-oh-attacks. The OH group at carbon 2' cuts the link of RNA beside it, in four states."""

from _b1 import page
from chb.figlib import FULL, figure
from chb.figlib.molecules import mechanism, steps

H = 3.6


@figure("b1-12-oh-attacks-its-neighbour", size=(FULL, H), kind="mechanism",
        alt="Four states of a ring of the sugar with a phosphate below it. First, an OH ion takes the proton of the OH group at carbon 2 prime, and the electrons of the bond stay at oxygen. Second, this negative oxygen atom sends an arrow to the phosphorus atom, and the double bond of phosphorus opens to its oxygen atom. Third, phosphorus has five oxygen neighbours. An arrow makes the double bond again, and the bond to the OCH3 group opens. Fourth, a small ring joins carbon 2 prime, carbon 3 prime and phosphorus, and the ion OCH3 minus is free.")
def f(c):
    page(c, FULL, H)
    steps(c, mechanism("mechanisms/rna-link-and-its-neighbour.yaml"), rows=(2, 2), at=(1.9, 9.0), gap=0.5, leading=0.75, bond=0.72)
