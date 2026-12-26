"""F7, Chapter 6, fig:chr-g-and-u. Two patterns of signs on trans-1,2-dichloroethene, in space."""

from _f7 import INVERSION, MIRROR, TURN, _spot, page
from _f7_06 import models, molecules

from chb.figlib import FULL, figure
from chb.molecule import solid


@figure("f7-06-g-and-u", size=(FULL, 2.5), kind="molecule-3d",
        alt="The flat molecule trans-1,2-dichloroethene two times, seen at a slant, with a purple point for the centre and two broken lines through it. At the left the two chlorine atoms have a plus and the two hydrogen atoms a minus, so opposite atoms have the same sign: g. At the right one chlorine and one hydrogen atom have a plus and their opposite atoms a minus: u.")
def both(c):
    page(c, FULL, 2.5)
    mol = molecules.structure("structures/e-1-2-dichloroethene.yaml")
    atoms, xyz = solid(mol)
    symbols = [a.symbol for a in atoms.atoms]
    outer = [k for k, s in enumerate(symbols) if s != "C"]
    cl, h = ([k for k in outer if symbols[k] == s] for s in ("Cl", "H"))
    for case, x in enumerate((3.4, 10.0)):
        v = (24, -38, 1.02, (x, 3.55))
        signs = {cl[0]: 1, cl[1]: 1 - 2 * case, h[0]: 1 if case else -1, h[1]: -1}
        for a, b in (cl, h):
            assert all(abs(p + q) < 1e-2 for p, q in zip(xyz[a], xyz[b], strict=True)) and signs[a] * signs[b] == 1 - 2 * case
        models.molecule(c, mol, v[0], v[1], scale=v[2], at=v[3], xyz=xyz)
        for a, b in (cl, h):
            t = 0.8 if a in cl else 0.76
            c.segment(_spot([t * q for q in xyz[a]], *v)[0], _spot([t * q for q in xyz[b]], *v)[0], color=INVERSION, width=1.0, dash="dashed")
        c.circle(v[3], 0.1, color=None, fill=INVERSION)
        for k, s in signs.items():
            p = _spot(tuple(q * (1.42 if symbols[k] == "Cl" else 1.45) for q in xyz[k]), *v)[0]
            c.label(p, "+" if s > 0 else "-", pos="center", size="large", color=TURN if s > 0 else MIRROR)
        c.text((x, 0.9), ("g: the same sign", "u: the opposite sign")[case])
        c.text((x, 0.4), "at the other side of the centre", size="small", color="mutedtext")
