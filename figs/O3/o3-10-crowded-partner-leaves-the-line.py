"""O3, Chapter 10, fig:may-crowd. Three amines under the same cation, to one scale. The shapes are computed, the distance is set."""

from _o3_10 import OUT, box, cluster, model, np, page, partner, places, record, rows, words
from _o3_10 import _turned as turned

from chb.figlib import FULL, figure

H = 2.45
THREE = ("propan-1-amine", "propan-2-amine", "2-methylpropan-2-amine")
GAP, SCALE = 2.6, 0.325                                   # angstroms from N to the middle carbon atom; cm for an angstrom
PKA = {r["partner"]: float(r["pKa"]) for r in rows("bases")}


def amine(name):
    """The amine with its nitrogen atom at 0 and the electron pair upwards."""
    mol = record(name)
    p = places(mol)
    n = next(i for i, a in enumerate(mol.atoms) if a.symbol == "N")
    p = p - p[n]
    near = [q / np.linalg.norm(q) for i, q in enumerate(p) if i != n and np.linalg.norm(q) < 1.7]
    p = turned(p, -sum(near), (0, 1, 0))
    c = min((i for i in range(len(p)) if i != n and np.linalg.norm(p[i]) > 1.2), key=lambda i: np.linalg.norm(p[i]))
    s = np.arctan2(p[c][2], p[c][0])
    return mol, p @ np.array([[np.cos(s), 0, -np.sin(s)], [0, 1, 0], [np.sin(s), 0, np.cos(s)]])


def cation():
    """The cation with its middle carbon atom over the nitrogen atom and its plane level."""
    mol = record("diphenylmethyl-cation")
    p = places(mol)
    a, b = p[1] - p[0], p[7] - p[0]
    p = turned(p - p[0], np.cross(a, b), (0, 1, 0))
    m = p[1] + p[7]
    s = np.arctan2(m[2], m[0]) - np.pi / 2
    return mol, p @ np.array([[np.cos(s), 0, -np.sin(s)], [0, 1, 0], [np.sin(s), 0, np.cos(s)]]) + (0, GAP, 0)


@figure("o3-10-crowded-partner-leaves-the-line", size=(FULL, H), kind="molecule-3d",
        alt="Three pictures with the same cation, two flat rings at a middle carbon atom, above an amine. The nitrogen atom points up to the middle carbon atom. Beside the nitrogen "
            "atom hangs one carbon chain, then two methyl groups, then three, and the three touch the space under the rings. N is 13.33, 12.00 and 10.48; the pKa is nearly the same.")
def crowd(c):
    page(c, FULL, H)
    for k, name in enumerate(THREE):
        x = 2.33 + 4.4 * k
        box(c, x - 2.13, 2.25, x + 2.13, 6.0)
        cluster(c, [cation(), amine(name)], (x, 3.75), SCALE, 0.0, 12.0, bonds=[((0, 0.35, 0), (0, GAP - 0.35, 0))], colour=OUT)
        words(c, x, 1.8, name)
        words(c, x, 1.3, f"$N = {partner(name)[0]:.2f}$", OUT)
        words(c, x, 0.8, rf"p$K_\mathrm{{a}}$ ${PKA[name]:.1f}$")
    model(c, 13.2, 0.3, "computed shapes; the distance of 0.26 nm is set, a model")
