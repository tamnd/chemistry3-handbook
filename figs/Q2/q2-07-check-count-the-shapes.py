"""Q2, Chapter 7, fig:cnf-check-count. Propane, ethanol and hexane as balls and sticks, from the records of structures/."""
from _q2_07 import FULL, figure, molecule, page, record, turned, words


@figure("q2-07-check-count-the-shapes", size=(FULL, 1.65), aspect="auto", kind="molecule-3d",
        alt="Three molecules as balls and sticks, marked A, B and C. A has three carbon atoms in a row. B has two carbon atoms and one oxygen atom that carries a hydrogen atom. C has six carbon atoms in a zigzag.")
def count(c):
    page(c, FULL, 1.65)
    for x, letter, name, ends in ((1.8, "A", "propane", (0, 2, 1)), (5.3, "B", "ethanol", (0, 2, 1)), (10.2, "C", "hexane", (0, 5, 1))):
        atoms = turned(record(name), *ends)
        molecule(c, atoms, (x, 2.2), scale=0.72, turn=-20, tilt=14, size=0.9)
        words(c, x, 0.3, letter)
