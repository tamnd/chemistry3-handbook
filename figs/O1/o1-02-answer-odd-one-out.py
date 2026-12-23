"""O1, Chapter 2, fig:drw-answer-odd. The answer to fig:drw-odd-one-out: the hydrogens at each place, and their sum."""

from _o1_02 import beside, hydrogens, page, record, skeleton
from chb.figlib import FULL, figure

H = 1.75
FOUR = (("A", "ethoxyethane", 1.9), ("B", "2-methylpropan-2-ol", 5.4), ("C", "oxolane", 8.4), ("D", "butan-2-ol", 11.5))


@figure("o1-02-answer-odd-one-out", size=(FULL, H), aspect="auto", kind="structure",
        alt="The four skeletons with the number of hydrogens at each carbon atom. A, B and D have 4 C, 10 H and 1 O. C has 4 C, 8 H and 1 O.")
def answer_odd(c):
    page(c, FULL, H)
    for letter, file, x in FOUR:
        mol = record(file)
        n = hydrogens(mol)
        assert n == (8 if letter == "C" else 10) and sum(a.symbol == "C" for a in mol.atoms) == 4
        d = skeleton(c, mol, (x, 2.5), bond=0.75)
        c.text((d.box[0] - 0.15, 4.0), rf"\textbf{{{letter}}}", color="accent")
        for k, a in enumerate(mol.atoms):
            if a.symbol == "C":
                c.text(d.atom(k + 1) + 0.27 * beside(d, k + 1), str(a.h), color="#B45309", size="small")
        c.text((x, 0.75), rf"$\mathrm{{C_4H_{{{n}}}O}}$", color="#BE123C" if n == 8 else "ink")
