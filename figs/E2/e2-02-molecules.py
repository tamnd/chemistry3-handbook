"""E2, Chapter 2: the molecules. Octanol in space, a fat beside it, the three of the check and the three of the problem."""

from _e2_02 import (
    FULL,
    WATER,
    figure,
    formula,
    page,
    words,
)
from chb.figlib import models, molecules

COLOURS = "real"


@figure("e2-02-octanol-molecule", size=(FULL, 1.9), kind="molecule-3d",
        alt="A ball and stick model of octan-1-ol: a zigzag of eight carbon atoms with their hydrogen atoms, and at one end an oxygen atom with a hydrogen atom. Words say that oil holds the long end and water the short end.")
def octanol(c):
    page(c, FULL, 1.9)
    c.fixed = 1.0
    models.molecule(c, molecules.structure("structures/octan-1-ol.yaml"), turn=8, tilt=14, scale=0.82, at=(6.73, 2.85))
    words(c, 5.0, 0.4, "this long end fits into oil", "#92600A")
    words(c, 11.0, 0.4, "this end holds water", WATER)


@figure("e2-02-fat-and-octanol", size=(FULL, 2.9), kind="structure",
        alt="Above a molecule of a fat: three long zigzag chains that point to the right, joined at the left by a piece with six oxygen atoms, which is marked. Below octan-1-ol, one shorter zigzag chain with one oxygen atom at the left, which is marked.")
def fat(c):
    page(c, FULL, 2.9)
    mol = molecules.structure("structures/tristearin.yaml")
    near = [i + 1 for i, a in enumerate(mol.atoms) if a.symbol == "O"]
    near += [i + 1 for i, a in enumerate(mol.atoms) if a.symbol == "C" and any(mol.atoms[b.b if b.a == i else b.a].symbol == "O" for b in mol.bonds if i in (b.a, b.b))]
    formula(c, "tristearin", 6.75, 4.7, 0.73, highlight=near)
    words(c, 13.2, 6.95, "a fat, tristearin", pos="left")
    d = formula(c, "octan-1-ol", 4.6, 0.95, 0.73, 180, highlight=(1,))
    words(c, d.box[2] + 0.5, 0.95, "octan-1-ol", pos="right")


@figure("e2-02-check-kow", size=(FULL, 1.7), kind="structure",
        alt="Three skeletal formulas. A: glucose, a ring with one oxygen in it and five OH groups. B: hexane, a zigzag of six carbon atoms. C: hexan-1-ol, a zigzag of six carbon atoms with an OH group at one end.")
def check(c):
    page(c, FULL, 1.7)
    for x, name, said, turn in ((2.3, "beta-d-glucose", "A", 0), (6.6, "hexane", "B", 0), (11.0, "hexan-1-ol", "C", 0)):
        formula(c, name, x, 2.5, 0.62, turn)
        words(c, x, 0.4, rf"\textbf{{{said}}}")


@figure("e2-02-problem-three-molecules", size=(FULL, 1.8), kind="structure",
        alt="Three skeletal formulas. Propanone, three carbon atoms and one oxygen. Phenol, a ring with one OH group. Hexachlorobenzene, a ring with a chlorine atom at each of its six corners.")
def three(c):
    page(c, FULL, 1.8)
    for x, name, said in ((2.2, "acetone", "propanone"), (6.5, "phenol", "phenol"), (11.0, "hexachlorobenzene", "hexachlorobenzene")):
        formula(c, name, x, 2.65, 0.68)
        words(c, x, 0.4, said)

