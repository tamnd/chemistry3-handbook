"""F4, Chapter 8, fig:chn-pristane. Pristane: four methyl groups, each at the fourth carbon after the one before."""

from _f4_chain import CHAIN, SIDE, WHERE, along, best_chain, branches, dots, name_of, page

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/pristane.yaml")
MAIN = best_chain(MOL)
AT = [k for k, _ in branches(MOL, MAIN)]
assert name_of(MOL) == "2,6,10,14-tetramethylpentadecane" and AT == [2, 6, 10, 14] and MOL.formula == "C19H40"
assert abs(MOL.molar_mass - 268.53) < 0.01 if hasattr(MOL, "molar_mass") else True


@figure("f4-08-pristane-structure", size=(FULL, 1.45), aspect="auto", kind="structure",
        alt="A chain of 15 carbons as a level zigzag, with one methyl group at each of the carbons 2, 6, 10 and 14. Between two of them lie "
            "four bonds of the chain, and an arrow with the number 4 marks each step.")
def pristane_structure(c):
    page(c, FULL, 1.45)
    mol = along(MOL)
    first = mol.xy[MAIN[0] - 1]
    b = 0.95
    at0 = (0.95 + b * (mol.xy[0][0] - first[0]), 1.6 + b * (mol.xy[0][1] - first[1]))
    d = molecules.skeletal(c, mol, at0, b)
    side = [m for _, m in branches(mol, MAIN)]
    dots(c, d, side, SIDE, r=0.12)
    dots(c, d, [MAIN[k - 1] for k in AT], CHAIN, r=0.1)
    for k, m in zip(AT, side, strict=True):
        p, q = d.atom(MAIN[k - 1]), d.atom(m)
        c.text((p[0], p[1] + (0.38 if p[1] > q[1] else -0.38)), rf"\strut \textbf{{{k}}}", color=WHERE)
    spots = [d.atom(MAIN[k - 1])[0] for k in AT]
    for a, z in zip(spots, spots[1:]):
        c.arrow((a + 0.1, 3.15), (z - 0.1, 3.15), color="mutedtext", width=0.8)
        c.text(((a + z) / 2, 3.42), r"\strut 4 bonds", color="mutedtext")
