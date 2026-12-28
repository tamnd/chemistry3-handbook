"""T4, Chapter 7: the curves and the blank cards of the lab."""

from _t4_07 import chem, CHLORINE_INK, dot, GONE, graph, GREY, IONS, MASS, page, SALT_INK, says, SODA_INK, SOLUBLE, words

from chb.figlib import FULL, figure

H = 3.3


@figure("t4-07-lab-solvay-on-paper", size=(FULL, H), aspect="auto", kind="graph",
        alt="Left: how many grams of four salts dissolve in 100 g of water from 0 to 40 degrees Celsius, with a dashed line at 20. Right: five cards for kiln, tower two times, drum, slaker and still, each with an empty field in and an empty field out.")
def f(c):
    page(c, FULL, H)
    f = graph(c, (0, 40), (0, 50), (1.1, 1.35, 5.7, 7.2), (0, 10, 20, 30, 40), (0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50), "temperature, °C", "grams in 100 g of water", down=0.75, yl=("0", "", "10", "", "20", "", "30", "", "40", "", "50"))
    c.segment(f(20, 0), f(20, 50), color=GREY, width=1.4, dash="dashed")
    for salt, ink, at in (("NH4Cl", CHLORINE_INK, 46), ("NH4HCO3", IONS["NH4"][1], 39.5), ("NaCl", SALT_INK, 34.5), ("NaHCO3", SODA_INK, 13)):
        points = [f(10 * k, v) for k, v in enumerate(SOLUBLE[salt][:5])]
        c.path(points, color=ink, width=1.6)
        for p in points:
            dot(c, *p, "measured", ink, 1.8)
        words(c, 5.8, f(0, at)[1], chem(salt), pos="right", colour=ink)
    for k, name in enumerate(("kiln", "tower, two times", "drum", "slaker", "still")):
        y = 6.5 - 1.3 * k
        c.rounded_rect(7.7, y - 0.55, 13.2, y + 0.6, 0.1, fill="#ffffff", color=GREY, width=1.0)
        words(c, 10.45, y + 0.37, name)
        c.segment((10.45, y - 0.5), (10.45, y + 0.12), color=GREY, width=0.7)
        c.segment((7.8, y + 0.12), (13.1, y + 0.12), color=GREY, width=0.5)
        words(c, 7.85, y - 0.12, "in", pos="right", colour=MASS)
        words(c, 10.6, y - 0.12, "out", pos="right", colour=GONE)
    says(c, 13.3, 0.3, "measured, the curves on the left")
