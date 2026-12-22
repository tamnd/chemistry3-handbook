"""P2, Chapter 8, fig:pro-carbonic-two-steps. Carbon dioxide in water gives two protons, and the second step is higher."""

from _p2_08 import PKA, PROTON

from chb.figlib import FULL, figure, molecules, tint
from chb.figlib import chem as ch

UP = (PKA["CO2"], PKA["HCO3-"])                        # the height of a step is its pKa
assert UP == (6.37, 10.33)
S = 0.27                                               # cm for one unit of pKa


@figure("p2-08-carbonic-two-steps", size=(FULL, 3.0), kind="structure",
        alt="A stair with two steps that go up to the right. On the floor are carbon dioxide and water. The first step is "
            "6.37 high and carries the hydrogencarbonate ion with one minus charge. The second step is 10.33 high and "
            "carries the carbonate ion with two minus charges. At each step one proton leaves.")
def carbonic_two_steps(c):
    c.fixed = 1.0
    h1, h2 = S * UP[0], S * (UP[0] + UP[1])
    stairs = [(-2.85, 0), (2.5, 0), (2.5, h1), (6.9, h1), (6.9, h2), (10.0, h2)]
    c.path([*stairs, (10.0, -0.3), (-2.85, -0.3)], closed=True, color=None, fill=tint("ink", 0.92))
    c.path(stairs, width=1.2)
    for name, x, y in (("carbon-dioxide", -2.6, 0.65), ("hydrogencarbonate", 3.35, h1 + 1.35), ("carbonate", 7.45, h2 + 1.35)):
        mol = molecules.structure(f"structures/{name}.yaml")
        molecules._place(c, x, y, lambda cc, p, mol=mol: molecules.lewis(cc, mol, at=p, highlight=(
            [len(mol.atoms) + 1] if mol.counts.get("H") else ())))
    c.label((0.2, 0.65), "+", gap=0, pos="center")
    molecules._place(c, 0.5, 0.65, lambda cc, p: molecules.lewis(cc, molecules.structure("structures/water.yaml"), at=p, h=()))
    for x, lo, hi, pk in ((2.5, 0, h1, UP[0]), (6.9, h1, h2, UP[1])):
        c.label((x + 0.1, (lo + hi) / 2), f"\\mathrm{{p}}K_\\mathrm{{a}} = {pk}", pos="right", gap=2)
        c.segment((x - 0.3, lo + 0.12), (x - 0.3, hi - 0.05), color=PROTON, width=1.1, arrow="->")
        c.label((x - 0.3, hi), ch.tex("H+"), pos="above", gap=3, color=PROTON)
