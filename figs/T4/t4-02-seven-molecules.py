"""T4, Chapter 2, fig:fed-seven-molecules. Five of the seven carriers as molecules in space. On screen the interactive fed-seven-molecules."""

from _t4_02 import FULL, figure, page, words

from chb.figlib import models, molecules

TURN = {"ammonia": (20, -15), "methanol": (70, 10), "ethene": (30, -25), "propene": (20, -25), "benzene": (25, -50)}


@figure("t4-02-seven-molecules", size=(FULL, 1.95), aspect="auto", kind="molecule-3d",
        alt="Five molecules side by side as balls and sticks. Ammonia is a low pyramid. Methanol has one carbon atom with an OH group. Ethene and propene have a double bond. Benzene is a flat ring of six carbon "
            "atoms.")
def views(c):
    page(c, FULL, 1.95)
    for k, name in enumerate(("ammonia", "methanol", "ethene", "propene", "benzene")):
        x = (1.2, 3.7, 6.4, 9.1, 12.0)[k]
        models.molecule(c, molecules.structure(f"structures/{name}.yaml"), TURN[name][0], TURN[name][1], scale=0.52, at=(x, 2.9))
        words(c, x, 0.8, name)
