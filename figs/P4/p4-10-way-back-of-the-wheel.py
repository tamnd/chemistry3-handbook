"""P4, Chapter 10, fig:whl-back. The choice of the hydrogen atom: on with bromine, or back with hydrogen bromide."""

from _p4_10 import BACK, FORWARD, FULL, card, gas, lines, page, pt, ring, way

from chb.figlib import figure

COLOURS = "real"
P, R = (3.0, 3.4), 2.0
pt.conserved({"H": 1, "Br2": 1}, {"HBr": 1, "Br": 1})
pt.conserved({"H": 1, "HBr": 1}, {"H2": 1, "Br": 1})


@figure("p4-10-way-back-of-the-wheel", size=(FULL, 2.7), aspect="auto", kind="mechanism",
        alt="Left, the wheel with a bromine atom at the top and a hydrogen atom at the bottom. From the hydrogen atom one arrow goes on round the "
            "wheel and another one goes back the way it came. Right, the two meetings. With a bromine molecule it gives hydrogen bromide and a "
            "bromine atom. With hydrogen bromide it gives hydrogen and a bromine atom, and one product is lost.")
def back(c):
    page(c, FULL, 2.7)
    ring(c, P, R, 66, -66, "muted", 1.2)
    ring(c, P, R, -114, -246, FORWARD, 2.4)
    ring(c, P, 1.35, -60, 58, BACK, 2.4)
    gas(c, P[0], P[1] + R, "Br", r=0.4)
    gas(c, P[0], P[1] - R, "H", r=0.4)
    c.text((P[0] - R + 0.2, P[1]), "on", pos="right", gap=0, color=FORWARD)
    c.text((P[0] + 1.15, P[1]), "back", pos="left", gap=0, color=BACK)
    for y, colour, meets, gives, words in ((5.05, FORWARD, "Br2", "HBr", ("the wheel goes on,", "one more product")),
                                           (1.75, BACK, "HBr", "H2", ("the wheel goes back,", "one product is lost"))):
        card(c, 6.0, y - 1.35, 13.35, y + 1.35, colour)
        gas(c, 6.7, y + 0.6, "H")
        c.label((7.4, y + 0.6), "+", pos="center")
        gas(c, 8.15, y + 0.6, meets)
        way(c, (8.95, y + 0.6), (9.95, y + 0.6), color=colour, width=1.5)
        gas(c, 10.7, y + 0.6, gives)
        c.label((11.5, y + 0.6), "+", pos="center")
        gas(c, 12.2, y + 0.6, "Br")
        lines(c, 9.68, y - 0.4, *words, color=colour)
