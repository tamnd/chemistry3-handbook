"""O2, Chapter 5, fig:acy-problem-ring. An acid with an OH at its other end, and the ring ester that it can make."""

from _o2_05 import both, page, shape, words

from chb.figlib import FULL, figure

H = 1.75


@figure("o2-05-problem-ring-ester", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, a zigzag chain of fifteen carbon atoms with an acid group at one end and an OH group at the other end. A double arrow leads to a ring of sixteen atoms with one "
            "oxygen atom in it and a C=O beside this atom, and one molecule of water.")
def ring_ester(c):
    page(c, FULL, H)
    shape(c, "15-hydroxypentadecanoic-acid", 3.75, 2.5, bond=0.47)
    both(c, (7.75, 2.4), 0.8)
    shape(c, "oxacyclohexadecan-2-one", 10.4, 2.3, bond=0.47)
    words(c, 12.3, 2.4, "+")
    words(c, 12.95, 2.4, r"$\mathrm{H_2O}$")
    words(c, 3.75, 0.25, "the open molecule", "muted")
    words(c, 10.4, 0.25, "the ring", "muted")
