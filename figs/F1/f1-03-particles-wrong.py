"""F1, Chapter 3, fig:bal-particles-wrong. A box with five H2 and one O2, and three answers for what is in it after the reaction."""

from collections import Counter

from _f1_03 import GREEN, RED, SHAPES

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them
BOXES = (
    ("before", ("H2", "O2", "H2", "H2", "H2", "H2")),
    ("(a)", ("H2O", "H2O")),
    ("(b)", ("H2O2", "H2", "H2", "H2", "H2")),
    ("(c)", ("H2O", "H2O", "H2", "H2", "H2")),
)


def atoms(names):
    out = Counter()
    for n in names:
        out.update(ch.atoms_of(n))
    return out


START = atoms(BOXES[0][1])
assert START == {"H": 10, "O": 2}
assert atoms(BOXES[1][1]) != START and atoms(BOXES[2][1]) == atoms(BOXES[3][1]) == START


@figure("f1-03-particles-wrong", size=(FULL, 2.3), kind="particles",
        alt="Four boxes. Before: five hydrogen molecules and one oxygen molecule. Box a: two water molecules and nothing else. Box b: one hydrogen peroxide "
            "and four hydrogen molecules. Box c: two water molecules and three hydrogen molecules.")
def particles_wrong(c):
    spots = ((1.2, 3.9), (3.2, 3.8), (1.2, 2.45), (3.2, 2.3), (1.2, 0.95), (3.2, 0.85))
    for k, (name, mols) in enumerate(BOXES):
        x = 5.35 * k + (0.0 if k == 0 else 0.6)
        c.polygon([(x, 0), (x + 4.4, 0), (x + 4.4, 4.8), (x, 4.8)], fill="white", color="muted", width=1.0)
        for (dx, dy), m in zip(spots, mols, strict=False):
            ch.molecule(c, (x + dx, dy), m, r=0.42, shapes=SHAPES)
        c.text((x + 2.2, 5.3), name, pos="center")
        if k:
            c.text((x + 2.2, -0.55), ("atoms are missing", "another substance", "right")[k - 1], pos="center", color=GREEN if k == 3 else RED)
    c.arrow((4.5, 2.4), (5.75, 2.4), width=1.2)
    c.view(-0.3, 21.4, -1.0, 5.8)
