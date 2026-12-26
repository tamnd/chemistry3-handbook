"""E2, Chapter 6: a molecule of carbon dioxide takes a photon and gives the energy to a neighbour, and the other way round."""

from _e2_06 import COMPUTED, FINE, FULL, card, figure, gas, heat, page, words

H = 2.75


@figure("e2-06-caught-and-shared", size=(FULL, H), kind="particles",
        alt="Two rows of three pictures. Upper row: a wavy ray reaches a straight CO2; the CO2 is bent and a nitrogen molecule comes near; the CO2 is straight again and both fly off with longer arrows. Lower row: a fast nitrogen molecule hits a straight CO2; the CO2 is bent and the nitrogen leaves with a shorter arrow; the CO2 is straight again and a wavy ray leaves it.")
def draw(c):
    page(c, FULL, H)
    X = (2.2, 6.7, 11.2)
    for y, names in ((4.85, ("a photon comes", "CO₂ bends, a neighbour comes", "both fly off faster")), (1.45, ("a fast neighbour comes", "CO₂ bends, the neighbour is slower", "a photon leaves"))):
        for x, n in zip(X, names, strict=True):
            card(c, x - 1.95, y - 0.85, x + 1.95, y + 1.35, fill="white")
            words(c, x, y - 1.15, n, size=FINE)
        for x in X[:2]:
            c.arrow((x + 2.02, y + 0.25), (x + 2.5, y + 0.25), width=1.4)
    v = lambda p, q: c.arrow(p, q, color=COMPUTED, width=1.5)
    y = 5.05
    heat(c, (0.55, y), (1.65, y), width=1.6)
    gas(c, 2.45, y, r=0.26, turn=90)
    gas(c, 6.0, y, r=0.26, turn=90, angle=125)
    gas(c, 7.7, y, "N2", r=0.26, turn=20)
    v((7.2, y - 0.05), (6.65, y - 0.1))
    gas(c, 10.6, y, r=0.26, turn=60)
    gas(c, 12.0, y + 0.1, "N2", r=0.26, turn=-35)
    v((10.2, y - 0.1), (9.42, y - 0.35))
    v((12.4, y + 0.25), (13.05, y + 0.75))
    y = 1.65
    gas(c, 2.9, y, r=0.26, turn=90)
    gas(c, 1.0, y, "N2", r=0.26, turn=60)
    v((1.35, y), (2.35, y))
    gas(c, 7.3, y, r=0.26, turn=90, angle=125)
    gas(c, 5.75, y, "N2", r=0.26, turn=10)
    v((5.3, y), (4.95, y))
    gas(c, 10.5, y, r=0.26, turn=90)
    heat(c, (10.95, y), (12.9, y), width=1.6)
