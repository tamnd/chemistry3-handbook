"""O1, Chapter 2, fig:drw-check-hidden. Ibuprofen with a number at each of its fifteen atoms: where are the 18 hydrogens?"""

from _o1_02 import hydrogens, page, record, skeleton
from chb.figlib import FULL, figure

H = 1.95
DRUG = record("ibuprofen")


@figure("o1-02-check-hidden-atoms", size=(FULL, H), aspect="auto", kind="drawing",
        alt="The skeleton of ibuprofen with a number from 1 to 15 at each corner, end and letter O. Only one hydrogen is written, in OH.")
def check_hidden_atoms(c):
    page(c, FULL, H)
    # 1 CH3, 2 CH, 3 CH3, 4 CH2, four CH of the ring, 9 CH, 10 CH3, 13 OH
    assert [a.h for a in DRUG.atoms] == [3, 1, 3, 2, 0, 1, 1, 0, 1, 3, 0, 0, 1, 1, 1] and hydrogens(DRUG) == 18
    skeleton(c, DRUG, (6.73, 2.5), bond=1.05, numbers=True)
