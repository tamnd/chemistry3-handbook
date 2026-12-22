"""F4, Chapter 5, fig:ske-limonene. The two double lines of limonene and what they do to the hidden hydrogens."""

from _f4_skel import COUNT, HIDDEN, MARK, hidden, page, skeleton

from chb.figlib import WIDE, figure, molecules

LIMONENE = molecules.structure("structures/limonene.yaml")
H = hidden(LIMONENE)
DOUBLE = [{b.a + 1, b.b + 1} for b in LIMONENE.bonds if b.order == 2]
assert LIMONENE.formula == "C10H16" and sum(H.values()) == 16 and DOUBLE == [{2, 3}, {8, 10}]


@figure("f4-05-double-bond-places", size=(WIDE, 2.05), aspect="auto", kind="structure",
        alt="The skeleton of limonene two times. On the left its two double lines are marked, one in the ring of six and one in the short "
            "branch. On the right each carbon has the number of its hidden hydrogens: 3, 0, 1, 2, 2, 1, 2 for the methyl group and the "
            "ring, and 0, 3, 2 for the branch.")
def double_bond_places(c):
    page(c, WIDE, 2.05)
    skeleton(c, LIMONENE, (2.6, 3.0), bond=0.95, highlight=sorted(DOUBLE[0] | DOUBLE[1]))
    c.text((2.6, 0.45), r"\strut two double lines", color=MARK)
    e = skeleton(c, LIMONENE, (8.0, 3.0), bond=0.95)
    for n, h in H.items():
        c.circle(e.atom(n), 0.19, n=40, fill=HIDDEN[h], color="white", width=1.0)
        c.text(e.atom(n), rf"\small {h}", color="white")
    c.text((8.0, 0.45), r"\strut 16 hidden hydrogens", color=COUNT)
