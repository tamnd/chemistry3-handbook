"""P6, Chapter 5, fig:stp-check-symmetry. Check question: ethene, benzene and chloromethane."""

from _p6_05 import FULL, models, molecules, page, words

from chb.figlib import figure


@figure("p6-05-check-symmetry", size=(FULL, 2.4), kind="molecule-3d",
        alt="Three molecules as balls and sticks: ethene, flat with two carbons and four hydrogens; benzene, a flat ring of six "
            "carbons with six hydrogens; chloromethane, one carbon with one chlorine above and three hydrogens below.")
def f(c):
    page(c, FULL, 2.4)
    for x, name, turn, tilt, y, k in ((2.3, "ethene", 15, 50, 3.4, 0.95), (6.75, "benzene", 0, 60, 3.4, 0.72),
                                      (11.2, "chloromethane", 25, 14, 3.5, 0.95)):
        models.molecule(c, molecules.structure(f"structures/{name}.yaml"), turn=turn, tilt=tilt, scale=k, at=(x, y))
        words(c, x, 0.75, name)
