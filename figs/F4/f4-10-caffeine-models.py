"""F4, Chapter 10, fig:rin-models. Caffeine and theobromine as models, seen from above and from the side. The still twin of
interactive/caffeine-models."""

import numpy as np
from _f4_hetero import CAFFEINE, THEOBROMINE, purine
from _f4_ring import COUNT, MARK, page
from chb.figlib import FULL, figure, models, molecules, tint
from chb.figlib.molecules import FILL

COLOURS = "real"
PAIR = (("caffeine", CAFFEINE, 3.5), ("theobromine", THEOBROMINE, 10.0))
MOLS = [molecules.structure(f"structures/{n}.yaml") for n, *_ in PAIR]
SCALE, TILT = 0.56, -35


def laid(mol, ring):
    """The places of all atoms, turned so that the nine ring atoms lie as in the drawing of caffeine, and flat."""
    full, xyz = models.mo.solid(mol)
    p = np.asarray(xyz, float)
    q = np.asarray(purine(MOLS[0], CAFFEINE).xy)[[n - 1 for n in CAFFEINE]] * 1.4
    q = np.column_stack([q, np.zeros(9)])
    a = p[[n - 1 for n in ring]]
    u, _, vt = np.linalg.svd((a - a.mean(0)).T @ (q - q.mean(0)))
    r = u @ np.diag([1, 1, np.sign(np.linalg.det(u @ vt))]) @ vt
    out = (p - a.mean(0)) @ r
    assert np.abs(out[[n - 1 for n in ring]] - (q - q.mean(0))).max() < 0.25
    heavy = [k for k, atom in enumerate(full.atoms) if atom.symbol != "H"]
    assert np.abs(out[heavy, 2]).max() < 0.01                          # all atoms but hydrogen lie in one plane
    up = [k for k in range(len(out)) if abs(out[k, 2]) > 0.5]
    near = {b.a if b.b in up else b.b for b in full.bonds if b.a in up or b.b in up}
    assert all(full.atoms[k].symbol == "H" for k in up) and len(up) == 2 * len(near) and all(mol.atoms[k].h == 3 for k in near)
    return out, near


PLACES = [laid(m, w) for m, (_, w, _) in zip(MOLS, PAIR, strict=True)]
assert [len(near) for _, near in PLACES] == [3, 2]
assert np.abs(PLACES[0][0][[n - 1 for n in CAFFEINE]] - PLACES[1][0][[n - 1 for n in THEOBROMINE]]).max() < 0.1


@figure("f4-10-caffeine-models", size=(FULL, 2.75), aspect="auto", kind="molecule-3d",
        alt="Caffeine and theobromine as balls and sticks, in the same position. A shaded disc marks the place where caffeine has a methyl group and "
            "theobromine a hydrogen. Below, both are seen from the side: all atoms lie on one line, and only hydrogen atoms stand above and below it.")
def caffeine_models(c):
    page(c, FULL, 2.75)
    for mol, (name, w, x), (xyz, _) in zip(MOLS, PAIR, PLACES, strict=True):
        first = xyz[w[0] - 1]
        new = next(k for k in [b.a + b.b - (w[0] - 1) for b in models.mo.solid(mol)[0].bonds if w[0] - 1 in (b.a, b.b)] if k + 1 not in w)
        p = models.view(first + 0.75 * (xyz[new] - first) / np.linalg.norm(xyz[new] - first) * 1.45, 0, TILT) * SCALE
        c.circle((x + p[0], 4.35 + p[1]), 0.62, n=50, fill=tint(COUNT, 0.7), color=None, layer=FILL)
        models.molecule(c, mol, turn=0, tilt=TILT, scale=SCALE, at=(x, 4.35), xyz=xyz)
        models.molecule(c, mol, turn=0, tilt=-90, scale=SCALE * 0.8, at=(x, 1.35), xyz=xyz)
        c.text((x, 0.35), rf"\strut \textbf{{{name}}}", color=MARK)
    c.text((6.75, 6.45), r"\strut from above", color="mutedtext")
    c.text((6.75, 1.95), r"\strut from the side", color="mutedtext")
