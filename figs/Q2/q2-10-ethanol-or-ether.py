"""Q2, Chapter 10, fig:irn-candidates. Dimethyl ether and two shapes of ethanol."""

from _q2_10 import FULL, atoms, frame, molecule, np, page, words

from chb.figlib import figure


@figure("q2-10-ethanol-or-ether", size=(FULL, 2.2), kind="molecule-3d",
        alt="Three models of balls and sticks. Left dimethyl ether, a bent chain of carbon, oxygen, carbon. Middle ethanol in its anti shape, the hydrogen atom on "
            "oxygen points away from the CH3 group. Right ethanol in its gauche shape, this hydrogen atom is turned to the side.")
def fig(c):
    page(c, FULL, 2.2)
    for x, name, (i, j, k), label in ((2.3, "dimethyl-ether", (0, 2, 1), "dimethyl ether"), (6.85, "ethanol-anti", (0, 1, 2), "ethanol, anti"),
                                      (11.4, "ethanol-gauche", (0, 1, 2), "ethanol, gauche")):
        t = frame(name, i, j, k)
        molecule(c, [(s, tuple(float(v) for v in t @ np.array(p))) for s, p in atoms(name)], (x, 3.2), scale=0.98, turn=-22, tilt=14, size=0.85)
        words(c, x, 0.5, label)
