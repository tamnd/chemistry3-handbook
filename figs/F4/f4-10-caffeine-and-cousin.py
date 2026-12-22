"""F4, Chapter 10, fig:rin-cousin. Caffeine and theobromine in the same position: one methyl group makes the difference."""

from chb.figlib import FULL, figure, molecules, tint
from chb.figlib import chem as ch
from chb.figlib.molecules import FILL

from _f4_hetero import CAFFEINE, THEOBROMINE, nine, purine
from _f4_ring import COUNT, MARK, molecule, page

PAIR = (("caffeine", CAFFEINE, (10, 14, 1), 3.3), ("theobromine", THEOBROMINE, (13, 1), 10.1))
MOLS = [molecules.structure(f"structures/{n}.yaml") for n, *_ in PAIR]
MASS = [ch.molar_mass(m.formula) for m in MOLS]
assert [round(m, 3) for m in MASS] == [194.194, 180.167] and round(MASS[0] - MASS[1], 3) == 14.027
assert [m.atoms[w[0] - 1].h for m, (_, w, *_) in zip(MOLS, PAIR, strict=True)] == [0, 1]


@figure("f4-10-caffeine-and-cousin", size=(FULL, 2.45), aspect="auto", kind="structure",
        alt="Caffeine and theobromine in the same position. At place 1, on a shaded disc, caffeine has a methyl group on the nitrogen and "
            "theobromine has a hydrogen. All else is equal. Caffeine is C8H10N4O2, 194.194 grams per mole. Theobromine is C7H8N4O2, 180.167.")
def cousin(c):
    page(c, FULL, 2.45)
    for mol, mass, (name, w, methyls, x) in zip(MOLS, MASS, PAIR, strict=True):
        d = molecule(c, purine(mol, w), (x, 3.95), bond=0.95, around=w, letters=methyls)
        p = d.atom(w[0])
        c.circle((p[0] - 0.32, p[1] + 0.17), 0.62, n=60, fill=tint(COUNT, 0.75), color=None, layer=FILL)
        ink = {n: COUNT if k == 1 else "mutedtext" for k, n in enumerate(w, 1)}
        nine(c, d, w, ink, ink, which=(1, 3, 7))
        c.text((x, 1.05), rf"\strut \textbf{{{name}}}", color=MARK)
        c.text((x, 0.45), rf"\strut {ch.formula(mol.formula) if hasattr(ch, 'formula') else mol.formula}, {mass:.3f} g/mol", color="mutedtext")
