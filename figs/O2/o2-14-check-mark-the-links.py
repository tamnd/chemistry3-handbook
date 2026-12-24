"""O2, Chapter 14, fig:ser-check-links. Aspartame, for the reader to mark."""

from _o2_14 import page, shape

from chb.figlib import FULL, figure

H = 2.25


@figure("o2-14-check-mark-the-links", size=(FULL, H), aspect="auto", kind="structure",
        alt="The skeletal formula of aspartame. In its middle stands a chain with two C=O groups, a nitrogen atom with one hydrogen atom, and two carbon atoms with side chains. One side "
            "chain ends in an acid group and the other one in a benzene ring. At one end of the chain there is an NH2 group, and at the other end an OCH3 group.")
def aspartame(c):
    page(c, FULL, H)
    shape(c, "aspartame", 6.73, 2.86, bond=0.92, letters=(1,))
