"""F4, Chapter 8, fig:chn-old-branch-names. Four old names of branches beside the names that are built."""

from _f4_chain import SIDE, branch_name, dots, hang, page
from _f4_tags import COUNT, MARK, tag

from chb.figlib import FULL, figure, molecules

FOUR = ((molecules.structure("structures/2-methylpropane.yaml"), 1, 0, "isopropyl", "propan-2-yl", "both are in use"),
        (molecules.structure("structures/2-methylbutane.yaml"), 1, 30, "isobutyl", "2-methylpropyl", "old labels only"),
        (molecules.structure("structures/2-methylbutane.yaml"), 5, 0, r"\textit{sec}-butyl", "butan-2-yl", "old labels only"),
        (molecules.structure("structures/2-2-dimethylpropane.yaml"), 1, 0, r"\textit{tert}-butyl", "tert-butyl", "the old name stays"))
for mol, root, _, _, new, _ in FOUR:
    assert branch_name(mol, mol.neighbours(root)[0], root) == new


@figure("f4-08-old-branch-names", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Four rows. Isopropyl is propan-2-yl, and both names are in use. Isobutyl is 2-methylpropyl and sec-butyl is butan-2-yl, and "
            "these two old names stand on old labels only. Tert-butyl keeps its old name.")
def old_branch_names(c):
    page(c, FULL, 2.55)
    for x, words in ((3.55, "old name"), (7.2, "built name"), (10.0, "today")):
        c.text((x, 6.1), rf"\strut {words}", pos="right", gap=0, color="mutedtext")
    for k, (mol, root, deg, old, new, note) in enumerate(FOUR):
        y = 5.1 - 1.4 * k
        c.segment((0.8, y - 0.55), (0.8, y + 0.55), color="#CBD5E1", width=5)
        m = hang(mol, root, deg)
        d = molecules.skeletal(c, m, (0.8 + 0.5 * m.xy[0][0], y + 0.5 * m.xy[0][1]), 0.5)
        dots(c, d, [mol.neighbours(root)[0]], SIDE, r=0.1)
        tag(c, 3.5, y - 0.31, old, 2.2, COUNT)
        c.arrow((5.95, y), (6.9, y), color="mutedtext", width=0.9)
        tag(c, 7.15, y - 0.31, new.replace("tert", r"\textit{tert}"), 2.5, MARK)
        c.text((10.0, y), rf"\strut {note}", pos="right", gap=0)
