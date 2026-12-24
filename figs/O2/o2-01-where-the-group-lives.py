"""O2, Chapter 1, fig:mov-where. Six things with C=O: sugar, protein, fat, polyester, aspirin and spearmint."""

from _o2 import page
from _o2_01 import S3, box, middle, say, shape, wavy

from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import Canvas

H = 3.6
S = S3
PROTEIN = shape("piece-of-a-protein", "CC(C)C(=O)NC(C)C", [(0, 0), (S, 0.5), (S, 1.5), (2 * S, 0), (2 * S, -1), (3 * S, 0.5), (4 * S, 0), (4 * S, -1), (5 * S, 0.5)])
FAT = shape("three-esters", "CC(=O)OCC(OC(C)=O)COC(C)=O",
            [(3 * S, 1.5), (2 * S, 2), (2 * S, 3), (S, 1.5), (0, 1), (0, 0), (-1, 0), (-1 - S, 0.5), (-1 - 2 * S, 0), (-1 - S, 1.5),
             (0, -1), (S, -1.5), (2 * S, -1), (3 * S, -1.5), (2 * S, 0)])
POLYESTER = shape("piece-of-a-polyester", "COC(=O)c1ccc(cc1)C(=O)OC",
                  [(-3 * S - 1.0, 0), (-3 * S - 0.13, -0.5), (-2 * S - 0.13, 0), (-2 * S - 0.13, 1), (-S - 0.13, -0.5), (-0.5, -1.36 + 0.0), (0.5, -1.36), (S + 0.13, -0.5),
                   (0.5, 0.36), (-0.5, 0.36), (2 * S + 0.13, 0), (2 * S + 0.13, 1), (3 * S + 0.13, -0.5), (3 * S + 1.0, 0)])


def cell(c, k, m, bond, groups, name, dx=0.0, dy=0.0, **kw):
    x, y = 2.27 + 4.46 * (k % 3), 6.85 - 4.55 * (k // 3)
    c.rounded_rect(x - 2.2, y - 2.25, x + 2.2, y + 2.2, 0.14, color="light", width=0.8, fill="white")
    d = middle(Canvas(), m, x + dx, y + 0.25 + dy, bond, **kw)
    for p, q in groups:
        box(c, d.atom(p), d.atom(q), 0.24)
    d = middle(c, m, x + dx, y + 0.25 + dy, bond, **kw)
    say(c, x, y - 1.95, name)
    return d


@figure("o2-01-where-the-group-lives", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Six fields. Glucose in its open form has one C=O, an aldehyde. A piece of a protein has an amide between two amino acids. A fat has three esters on one small molecule. "
            "A piece of polyester has an ester on each side of a benzene ring. Aspirin has a carboxylic acid and an ester. Carvone from spearmint has a ketone in a ring. A shaded box marks each C=O.")
def where(c):
    page(c, FULL, H)
    read = lambda name: molecules.structure(f"structures/{name}.yaml")
    cell(c, 0, read("glucose-open"), 0.54, ((1, 2),), "a sugar: glucose, open form")
    d = cell(c, 1, PROTEIN, 0.62, ((4, 5),), "a protein")
    for a, s in ((1, -1), (9, 1)):
        p = d.atom(a)
        wavy(c, p, (p[0] + 0.55 * s, p[1] + 0.0), 2)
    d = cell(c, 2, FAT, 0.48, ((2, 3), (8, 10), (13, 15)), "a fat")
    for a, s in ((1, 1), (9, -1), (14, 1)):
        p = d.atom(a)
        wavy(c, p, (p[0] + 0.7 * s, p[1]), 2)
    d = cell(c, 3, POLYESTER, 0.48, ((3, 4), (11, 12)), "a polyester")
    for a, s in ((1, -1), (14, 1)):
        p = d.atom(a)
        wavy(c, p, (p[0] + 0.32 * s, p[1]), 1)
    cell(c, 4, read("aspirin"), 0.62, ((2, 3), (11, 12)), "aspirin")
    cell(c, 5, read("carvone-r"), 0.68, ((7, 8),), "spearmint: carvone")
