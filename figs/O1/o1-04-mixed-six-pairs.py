"""O1, Chapter 4, fig:psh-mix-pairs. Six pairs of drawings, in no order."""

import dataclasses

from _o1_04 import page, put, state, step, words

from chb.figlib import FULL, figure, molecules

H = 2.95


def record(name, turned=False):
    mol = molecules.structure(f"structures/{name}.yaml")
    return dataclasses.replace(mol, xy=[(-p[0], -p[1]) for p in mol.xy]) if turned else mol


PAIRS = (("A", "3-methylhexane", "3-methylhexane"), ("B", "ethanoate-two-drawings", None), ("C", "butane", "2-methylpropane"),
         ("D", "phenol", "phenoxide"), ("E", "ethenolate-two-drawings", None), ("F", "ethanal", "ethenol"))


@figure("o1-04-mixed-six-pairs", size=(FULL, H), aspect="auto", kind="structure",
        alt="Six pairs. A: a chain of six carbon atoms with a branch at the third, drawn twice, once turned by half a turn. B: ethanoate with the "
            "charge at one oxygen and at the other. C: butane and 2-methylpropane. D: phenol and its ion. E: an ion with two carbon atoms and one "
            "oxygen, with the charge at oxygen and at carbon. F: ethanal and ethenol.")
def six_pairs(c):
    page(c, FULL, H)
    for k, (letter, one, two) in enumerate(PAIRS):
        x, y = 0.35 + 6.9 * (k % 2), 6.35 - 2.6 * (k // 2)
        words(c, x, y + 0.75, letter, "accent")
        for j in (0, 1):
            at = x + 0.55 + 3.05 * j
            if two is None:
                state(c, step(one), j + 1, at, y, bond=0.8, arrows=False)
            else:
                mol = record((one, two)[j], turned=letter == "A" and j == 1)
                put(c, lambda cc, p, mol=mol: molecules.skeletal(cc, mol, p, bond=0.68), at, y)
