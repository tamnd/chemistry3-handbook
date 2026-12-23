"""O1, Chapter 4, fig:psh-error-charge. A minus sign with a pair beside it, and a minus sign without one."""

from _o1_04 import RIGHT, WRONG, page, put, ring, words

from chb.figlib import FULL, figure, molecules

H = 1.9


@figure("o1-04-error-from-the-charge", size=(FULL, H), aspect="auto", kind="drawing",
        alt="On the left a hydroxide ion: oxygen has three lone pairs and a minus sign, and a ring marks a lone "
            "pair. The words are: a pair stands beside the sign. On the right the ion BH4 with a minus sign at "
            "boron, four lines to hydrogen and no lone pair. A ring marks one of the lines, and the words are: no "
            "pair at the sign, the pairs are in the lines.")
def error_from_the_charge(c):
    page(c, FULL, H)
    c.segment((6.75, 0.3), (6.75, 4.6), color="light", width=0.8)
    d = put(c, lambda cc, p: molecules.lewis(cc, molecules.structure("structures/hydroxide.yaml"), p, bond=1.2), 2.3, 2.8)
    o = d.atom(1)
    ring(c, o + [-0.22, 0.0], 0.2, RIGHT)
    words(c, 3.4, 0.7, "a pair stands beside the sign", RIGHT)
    d = put(c, lambda cc, p: molecules.lewis(cc, molecules.structure("structures/tetrahydroborate.yaml"), p, bond=1.05), 8.9, 2.9)
    b, h = d.atom(1), max((d.atom(n) for n in (2, 3, 4, 5)), key=lambda p: p[0])
    ring(c, (b + h) / 2, 0.3, RIGHT)
    words(c, 10.05, 0.95, "no pair at the sign:", WRONG)
    words(c, 10.05, 0.5, "the pairs are in the lines", RIGHT)
