"""T4, Chapter 7: the ring of Solvay with its five boxes."""

from _t4_07 import arrow, chem, ENERGY, GONE, MASS, page, ROUND, SALT_INK, says, SODA_INK, unit, words

from chb.figlib import FULL, figure

H = 3.0


@figure("t4-07-solvay-ring", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five boxes: kiln, tower, drum, slaker, still. Limestone goes into the kiln, which has a fire. Carbon dioxide goes to the tower, lime to the slaker. Salt goes into the tower. The powder goes from the tower to the drum, soda ash leaves the drum, carbon dioxide goes back to the tower. Ammonium chloride goes from the tower down to the still, ammonia goes back up in violet. Calcium chloride leaves the still.")
def f(c):
    page(c, FULL, H)
    unit(c, 3.3, 5.1, "kiln", w=1.9, h=1.0, colour=ENERGY)
    unit(c, 7.2, 5.1, "tower", w=2.1, h=1.0)
    unit(c, 10.6, 5.1, "drum", w=1.7, h=1.0)
    unit(c, 3.3, 1.9, "slaker", w=1.9, h=1.0)
    unit(c, 7.2, 1.9, "still", w=2.1, h=1.0)

    arrow(c, [(1.4, 5.1), (2.3, 5.1)])
    words(c, 0.85, 5.6, "limestone", colour=MASS)
    words(c, 0.8, 5.1, chem("CaCO3"), colour=MASS)
    arrow(c, [(3.3, 6.75), (3.3, 5.65)], "energy")
    words(c, 3.3, 7.05, "fire", colour=ENERGY)
    arrow(c, [(4.3, 5.1), (6.1, 5.1)])
    words(c, 5.2, 5.4, chem("CO2"), colour=MASS)
    arrow(c, [(6.7, 6.75), (6.7, 5.65)], colour=SALT_INK)
    words(c, 6.7, 7.05, "salt and water", colour=SALT_INK)
    arrow(c, [(8.3, 5.1), (9.7, 5.1)])
    words(c, 9.0, 4.75, chem("NaHCO3"), colour=MASS)
    arrow(c, [(10.6, 5.65), (10.6, 6.4), (7.8, 6.4), (7.8, 5.65)], "round")
    words(c, 9.3, 6.7, chem("CO2") + " goes back", colour=ROUND)
    arrow(c, [(11.5, 5.1), (12.4, 5.1)], colour=SODA_INK)
    words(c, 12.55, 5.75, ["soda ash", chem("Na2CO3")], colour=SODA_INK)
    arrow(c, [(3.3, 4.55), (3.3, 2.45)])
    words(c, 2.45, 3.5, ["lime", chem("CaO")], colour=MASS)
    arrow(c, [(4.3, 1.9), (6.1, 1.9)])
    words(c, 5.2, 2.2, chem("Ca(OH)2"), colour=MASS)
    arrow(c, [(6.6, 4.55), (6.6, 2.45)])
    words(c, 5.75, 3.5, chem("NH4Cl"), colour=MASS)
    arrow(c, [(7.8, 2.45), (7.8, 4.55)], "round")
    words(c, 9.15, 3.5, ["ammonia " + chem("NH3"), "goes round"], colour=ROUND)
    arrow(c, [(8.3, 1.9), (9.7, 1.9)], colour=GONE)
    words(c, 11.4, 1.9, ["calcium chloride " + chem("CaCl2"), "in water"], colour=GONE)
    words(c, 1.0, 1.9, "water", colour=SALT_INK)
    arrow(c, [(1.5, 1.9), (2.3, 1.9)], colour=SALT_INK)
    says(c, 13.3, 0.4, "drawn, two passes through the tower")
