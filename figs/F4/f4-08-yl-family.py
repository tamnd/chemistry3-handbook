"""F4, Chapter 8, fig:chn-yl-family. The eight branches with up to four carbons, each on a piece of a chain."""

from _f4_chain import SIDE, branch_name, dots, hang, page, whole_branch

from chb.figlib import FULL, figure, molecules


EIGHT = ((molecules.structure("structures/ethane.yaml"), 1, 0, "methyl"), (molecules.structure("structures/propane.yaml"), 1, 30, "ethyl"),
         (molecules.structure("structures/butane.yaml"), 1, 30, "propyl"), (molecules.structure("structures/2-methylpropane.yaml"), 1, 0, "propan-2-yl"),
         (molecules.structure("structures/pentane.yaml"), 1, 30, "butyl"), (molecules.structure("structures/2-methylbutane.yaml"), 5, 0, "butan-2-yl"),
         (molecules.structure("structures/2-methylbutane.yaml"), 1, 30, "2-methylpropyl"), (molecules.structure("structures/2-2-dimethylpropane.yaml"), 1, 0, "tert-butyl"))
for mol, root, _, name in EIGHT:
    first, = mol.neighbours(root)
    assert branch_name(mol, first, root) == name, (branch_name(mol, first, root), name)
assert [len(m.atoms) - 1 for m, *_ in EIGHT] == [1, 2, 3, 3, 4, 4, 4, 4]


@figure("f4-08-yl-family", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Eight branches, each on a grey bar that stands for the chain: methyl, ethyl, propyl and propan-2-yl in the first row, butyl, "
            "butan-2-yl, 2-methylpropyl and tert-butyl in the second row. A dot marks the carbon that holds on to the chain.")
def yl_family(c):
    page(c, FULL, 2.5)
    for k, (mol, root, deg, name) in enumerate(EIGHT):
        x, y = 0.6 + 3.35 * (k % 4), 5.0 - 3.1 * (k // 4)
        c.segment((x, y - 0.95), (x, y + 0.95), color="#CBD5E1", width=6)
        m = hang(mol, root, deg)
        d = molecules.skeletal(c, m, (x + 0.72 * m.xy[0][0], y + 0.72 * m.xy[0][1]), 0.72)
        first, = mol.neighbours(root)
        assert len(whole_branch(mol, first, root)) == len(mol.atoms) - 1
        dots(c, d, [first], SIDE, r=0.12)
        show = name.replace("tert", r"\textit{tert}")
        c.text((x - 0.15, y - 1.35), rf"\strut {show}", pos="right", gap=0, color=SIDE)
