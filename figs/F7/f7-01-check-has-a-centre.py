"""F7, Chapter 1, fig:kal-has-centre. Methane, ethane, benzene and water, for the check."""

from _f7 import page

from chb.figlib import FULL, figure, models, molecules

FOUR = (("methane", (22, 14), 1.25), ("ethane", (62, 14), 0.95), ("benzene", (20, 32), 0.6), ("water", (0, 6), 1.4))


@figure("f7-01-check-has-a-centre", size=(FULL, 1.9), kind="molecule-3d",
        alt="Four molecules side by side. Methane has four hydrogen atoms round one carbon atom. Ethane has two carbon atoms with three hydrogen atoms each, and those at one end stand in the gaps of those at the other end. Benzene is a flat ring of six carbon and six hydrogen atoms. Water has a bend.")
def four(c):
    page(c, FULL, 1.9)
    for k, (name, way, scale) in enumerate(FOUR):
        x = 1.75 + 3.33 * k
        models.molecule(c, molecules.structure(f"structures/{name}.yaml"), *way, scale=scale, at=(x, 2.75))
        c.text((x, 0.35), name)
