"""T1, Chapter 9, Section 4. All that a flame of two molecules of methane has to warm, with exactly enough air and with twice as much."""

from _t1_09 import FULL, MASS, figure, page, panel, words

from chb.figlib import particles as pt

H = 3.1
def lay(c, x0, cols, things, step):
    """The particles in rows, each one turned by its own angle."""
    for k, g in enumerate(things):
        i, j = k % cols, k // cols
        pt.molecule(c, (x0 + step * i, 6.5 - 0.92 * j), g, r=0.17, turn=(67 * k) % 360)


@figure("t1-09-nitrogen-warms-too", size=(FULL, H), kind="particles",
        alt="Two panels of particles. With exactly enough air: two carbon dioxide, four water and fifteen nitrogen. With twice the air: two carbon dioxide, four water, thirty nitrogen and four oxygen that are left over. The heat is the same in both.")
def way(c):
    page(c, FULL, H)
    few = ["N2", "CO2", "N2", "N2", "H2O", "N2", "N2", "H2O", "N2", "N2", "N2", "N2", "H2O", "N2", "N2", "CO2", "N2", "N2", "H2O", "N2", "N2"]
    many = ["N2", "N2", "CO2", "N2", "O2", "N2", "N2", "N2", "H2O", "N2", "N2", "N2", "N2", "O2", "N2", "N2", "N2", "N2", "H2O", "N2",
            "N2", "O2", "N2", "N2", "H2O", "N2", "N2", "N2", "N2", "N2", "CO2", "N2", "N2", "N2", "O2", "N2", "N2", "H2O", "N2", "N2"]
    assert [few.count(g) for g in ("CO2", "H2O", "N2", "O2")] == [2, 4, 15, 0] and [many.count(g) for g in ("CO2", "H2O", "N2", "O2")] == [2, 4, 30, 4]
    panel(c, 0.1, 1.25, 4.9, 7.6, "exactly enough air")
    panel(c, 5.1, 1.25, 13.35, 7.6, "twice the air")
    lay(c, 0.75, 5, few, 0.86)
    lay(c, 5.75, 9, many, 0.86)
    words(c, 2.5, 1.6, "15 N₂ and 6 that were made", colour=MASS)
    words(c, 9.2, 1.6, "30 N₂, 4 O₂ left over, and 6 that were made", colour=MASS)
    pt.key(c, (3.2, 0.6), {"N2": 1, "CO2": 1, "H2O": 1, "O2": 1}, r=0.17, step=2.2)
