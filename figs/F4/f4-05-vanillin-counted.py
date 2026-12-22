"""F4, Chapter 5, fig:ske-vanillin. Vanillin with the count of the hidden hydrogens at each carbon."""

from _f4_skel import HIDDEN, hidden, page, skeleton

from chb.figlib import WIDE, figure, molecules

COLOURS = "real"
VANILLIN = molecules.structure("structures/vanillin.yaml")
H = hidden(VANILLIN)
assert VANILLIN.formula == "C8H8O3" and len(VANILLIN.atoms) == 11 and len(VANILLIN.bonds) == 11 and sum(H.values()) == 7


@figure("f4-05-vanillin-counted", size=(WIDE, 2.0), aspect="auto", kind="structure",
        alt="The skeleton of vanillin on the left: a ring of six with three double lines, OH, OCH3 as a line from O, and CH=O. On the right "
            "the same with the hidden hydrogens of each carbon: 3 at the end, 1 at the carbon with the double line to O, 1 at each of three corners "
            "of the ring, 0 at the three others.")
def vanillin_counted(c):
    page(c, WIDE, 2.0)
    skeleton(c, VANILLIN, (2.5, 2.95), bond=0.85)
    d = skeleton(c, VANILLIN, (7.9, 2.95), bond=0.85)
    for n, h in H.items():
        c.circle(d.atom(n), 0.19, n=40, fill=HIDDEN[h], color="white", width=1.2)
        c.text(d.atom(n), str(h), color="white", size="footnotesize", tick=True)
    c.text((2.5, 0.4), r"\strut 8 carbons and 3 oxygens")
    c.text((7.9, 0.4), r"\strut 7 H hidden and 1 written")
