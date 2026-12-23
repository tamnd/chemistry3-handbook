"""O1, Chapter 2, fig:drw-pentanes. Three molecules C5H12 and their boiling points."""

from _o1_02 import STRUT, Graph, boiling, hydrogens, page, record, skeleton
from chb.figlib import FULL, figure

H = 2.05
FILES = ("pentane", "2-methylbutane", "2-2-dimethylpropane")
THREE = tuple(zip(FILES, (boiling()["alkane"][5], 27.9, 9.5), strict=True))       # the second and the third as in P1 Chapter 14


@figure("o1-02-three-pentanes-again", size=(FULL, H), aspect="auto", kind="graph",
        alt="Skeletons of pentane, 2-methylbutane and 2,2-dimethylpropane, one under the other, and bars of their boiling points: 36.1, 27.9 and "
            "9.5 degrees Celsius. The rounder the molecule, the shorter the bar.")
def three_pentanes(c):
    page(c, FULL, H)
    g = Graph(c, 6.0, 1.05, 6.4, 3.75, (0, 40), (0, 3)).ticks((0, 10, 20, 30, 40), (), "boiling point in °C")
    for k, (f, t) in enumerate(THREE):
        mol = record(f)
        assert hydrogens(mol) == 12 and sum(a.symbol == "C" for a in mol.atoms) == 5
        y = 2.5 - k
        skeleton(c, mol, (1.4, g.at(0, y)[1]), bond=0.6)
        c.text((5.85, g.at(0, y)[1]), STRUT + f.replace("2-2-", "2,2-"), pos="left", gap=0)
        p, q = g.at(0, y - 0.24), g.at(t, y + 0.24)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill="#475569", color=None)
        c.text((q[0] + 0.12, g.at(0, y)[1]), STRUT + f"{t:.1f}", pos="right", gap=0)
