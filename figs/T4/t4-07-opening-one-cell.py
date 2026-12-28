"""T4, Chapter 7: one cell, what goes in and three customers."""

from _t4_07 import arrow, cell, CHLORINE_INK, ENERGY, HYDROGEN_INK, MASS, page, says, SODA_INK, unit, words

from chb.figlib import FULL, figure

H = 2.5


@figure("t4-07-opening-one-cell", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Salt, water and electricity go into a cell. Three arrows leave it: 1000 kilograms of chlorine to a pipe maker, 1128 kilograms of caustic soda to a paper mill, 28 kilograms of hydrogen to a boiler.")
def f(c):
    page(c, FULL, H)
    cell(c, 4.6, 1.5, 7.8, 4.4)
    words(c, 6.2, 5.35, "one cell")
    for y, what, much in ((3.7, "salt", "1648 kg"), (2.3, "water", "508 kg")):
        words(c, 1.4, y, [what, much], colour=MASS)
        arrow(c, [(2.3, y), (4.5, y)])
    words(c, 6.2, 0.45, "electricity", colour=ENERGY)
    arrow(c, [(6.2, 0.7), (6.2, 1.45)], "energy")
    for y, what, much, who, ink in ((5.0, "chlorine", "1000 kg", "a maker of pipes", CHLORINE_INK), (3.1, "caustic soda", "1128 kg", "a paper mill", SODA_INK), (1.2, "hydrogen", "28 kg", "a boiler", HYDROGEN_INK)):
        arrow(c, [(7.95, 3.0 + 0.35 * (y - 3.1)), (8.5, y), (10.4, y)], colour=ink)
        words(c, 9.35, y + 0.3, what, colour=ink)
        words(c, 9.35, y - 0.3, much, colour=ink)
        unit(c, 11.9, y, who, w=2.8, h=0.9, colour=ink)
    says(c, 13.3, 0.3, "drawn, masses computed")
