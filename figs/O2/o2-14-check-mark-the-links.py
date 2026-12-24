"""O2, Chapter 14, fig:ser-check-links. A chain of three units, V-S-A, for the reader to mark."""

from _o2_14 import page, shape

from chb.figlib import FULL, figure

H = 2.25


@figure("o2-14-check-mark-the-links", size=(FULL, H), aspect="auto", kind="structure",
        alt="The skeletal formula of a chain of three units, valine, serine and alanine, at pH 7. From left to right: an NH3 group with a plus, a carbon atom with a side chain that forks, a C=O "
            "group, an N-H group, a carbon atom with a CH2OH side chain, a C=O group, an N-H group, a carbon atom with a CH3 side chain, and an acid group with a minus.")
def chain_of_three(c):
    page(c, FULL, H)
    shape(c, "valyl-seryl-alanine", 6.73, 2.86, bond=0.92)
