"""Q2, Chapter 10, fig:irn-candidates. Dimethyl ether and two shapes of ethanol."""

from _q2_10 import FULL, SMALL, atoms, dist3, frame, molecule, np, page, words

from chb.figlib import figure

HF = ("HF", "6-31g*")


def seen(name, method):
    """The model with its heavy atoms in the plane of the page: the way between the two carbon atoms goes to the right, and oxygen stands above it."""
    a = atoms(name, method)
    o = next(i for i, (s, _) in enumerate(a) if s == "O")
    far, near = sorted((i for i, (s, _) in enumerate(a) if s == "C"), key=lambda i: -dist3(a[i][1], a[o][1]))
    t = frame(name, far, near, o, method)
    return [(s, tuple(float(v) for v in t @ np.array(p))) for s, p in a]


@figure("q2-10-ethanol-or-ether", size=(FULL, 2.3), kind="molecule-3d",
        alt="Three models of balls and sticks. Left dimethyl ether, a bent chain of carbon, oxygen, carbon. Middle ethanol in its anti shape, the hydrogen atom on "
            "oxygen points away from the CH3 group. Right ethanol in its gauche shape, this hydrogen atom is turned to the side.")
def fig(c):
    page(c, FULL, 2.3)
    for x, name, method, label in ((2.3, "dimethyl-ether", ("B3LYP", "6-31g*"), "dimethyl ether"), (6.85, "ethanol-anti", ("B3LYP", "6-31g*"), "ethanol, anti"),
                                   (11.4, "ethanol-gauche", HF, "ethanol, gauche")):
        molecule(c, seen(name, method), (x, 3.55), scale=0.98, turn=-22, tilt=14, size=0.85)
        words(c, x, 1.0, label)
        words(c, x, 0.45, method[0] + "/6-31G*", size=SMALL)
