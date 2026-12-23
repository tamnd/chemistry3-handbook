"""A2, Chapter 11, fig:noe-cis-trans-ring. cis- and trans-2-Methylcyclopropane-1-carboxylic acid as models, with one distance."""

from _a2_11 import FULL, NOE, between, figure, frames, models, molecules, np, page, solid, words

METHYL, C2, C3, C1, ACID, H1 = 0, 1, 2, 3, 4, 13                           # numbers from 0 in both records
SCALE, TILT = 0.85, 14


def upright(xyz):
    """The ring flat on the table with the side C1-C2 in front, C2 on the left, and the CH3 group above it."""
    n = np.cross(xyz[C2] - xyz[C1], xyz[C3] - xyz[C1])
    n = n / np.linalg.norm(n) * (1 if np.dot(xyz[METHYL] - xyz[C2], n) > 0 else -1)
    x = xyz[C1] - xyz[C2]
    x = x / np.linalg.norm(x)
    out = (xyz - (xyz[C1] + xyz[C2]) / 2) @ np.stack([x, n, np.cross(x, n)]).T
    return out if out[C3][2] < 0 else out * (1, 1, -1)                     # the mirror image has the same distances


@figure("a2-11-problem-cis-trans-ring", size=(FULL, 2.7), aspect="auto", kind="structure",
        alt="Two models of a ring of three carbon atoms. Left, the CH3 group and the acid group are both above the ring, and the hydrogen atom on carbon 1 "
            "points down; a dotted thread from the CH3 group to it says 4.0 angstroms. Right, the CH3 group is above the ring and the acid group below "
            "it, and the hydrogen atom on carbon 1 points up; the thread says 2.9 angstroms.")
def two(c):
    page(c, FULL, 2.7)
    for (x, _, _), kind, mean in zip(frames(c, ("on one side", "on two sides"), 6.2), ("cis", "trans"), (3.95, 2.90), strict=True):
        name = f"2-methylcyclopropane-1-carboxylic-acid-{kind}"
        mol, xyz = solid(name)
        assert mol.atoms[H1].symbol == "H" and abs(np.linalg.norm(xyz[H1] - xyz[C1]) - 1.09) < 0.02
        r = [np.linalg.norm(xyz[i] - xyz[H1]) for i, a in enumerate(mol.atoms) if a.symbol == "H" and np.linalg.norm(xyz[i] - xyz[METHYL]) < 1.15]
        assert len(r) == 3 and abs(np.mean([v ** -6 for v in r]) ** (-1 / 6) - mean) < 0.03, r
        p, at = upright(xyz), (x - 0.5, 3.0)
        models.molecule(c, molecules.structure(f"structures/{name}.yaml"), 0, TILT, SCALE, at, xyz=p)
        a, b = (np.array(at) + SCALE * models.view(p[i], 0, TILT)[:2] for i in (METHYL, H1))
        m = between(c, a, b, colour=NOE, bend=0.0 if kind == "cis" else 0.35, short=0.36, width=1.9)
        words(c, *((at[0], at[1] - 1.3) if kind == "cis" else (m[0] + 0.3, m[1] + 0.4)), f"{mean:.1f} Å", colour=NOE)
