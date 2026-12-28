"""T4, Chapter 7: how much of four salts dissolves in water."""

from _t4_07 import chem, CHLORINE_INK, dot, graph, IONS, page, SALT_INK, says, SODA_INK, SOLUBLE, words

from chb.figlib import FULL, figure

H = 2.7


@figure("t4-07-why-the-salt-falls-out", size=(FULL, H), aspect="auto", kind="graph",
        alt="Temperature from 0 to 60 degrees Celsius to the right, grams that dissolve in 100 g of water from 0 to 60 upwards. Ammonium chloride from 29 to 55, ammonium hydrogencarbonate from 12 to 59, sodium chloride nearly level at 36, sodium hydrogencarbonate at the bottom from 7 to 16. Filled dots are measured.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 60), (0, 60), (1.5, 1.35, 9.0, 5.8), (0, 10, 20, 30, 40, 50, 60), (0, 10, 20, 30, 40, 50, 60), "temperature, °C", "grams in 100 g of water", down=0.75)
    for salt, ink, name, at in (("NH4HCO3", IONS["NH4"][1], "ammonium hydrogencarbonate", 66), ("NH4Cl", CHLORINE_INK, "ammonium chloride", 54.0), ("NaCl", SALT_INK, "table salt", 37.0), ("NaHCO3", SODA_INK, "sodium hydrogencarbonate", 16.0)):
        points = [f(10 * k, v) for k, v in enumerate(SOLUBLE[salt]) if v is not None]
        c.path(points, color=ink, width=1.8)
        for p in points:
            dot(c, *p, "measured", ink, 2)
        words(c, 9.2, f(0, at)[1], name, pos="right", colour=ink)
        words(c, 9.2, f(0, at)[1] - 0.42, chem(salt), pos="right", colour=ink)
    says(c, 13.3, 0.35, "measured")
