"""Q2, Chapter 1, fig:pln-three-views. A liquid in a glass, its molecules, and the nine lines of an input file."""
from _q2_01 import ETHANOL, FILL, FULL, STRUT, card, ethanol, figure, lines, math, molecule, np, page, tint


@figure("q2-01-three-views-ethanol", size=(FULL, 3.0), aspect="auto", kind="three-views",
        alt="Three pictures side by side. Left, a glass with a clear liquid. Middle, five molecules of ethanol in different positions, close together, with small arrows for their motion. "
            "Right, a card with nine lines: two carbon atoms, one oxygen atom and six hydrogen atoms, each with three numbers.")
def views(c):
    page(c, FULL, 3.0)
    for x, words in ((2.05, "what you see"), (6.6, "what the molecules do"), (11.25, "what the program gets")):
        c.text((x, 7.3), STRUT + words, color="muted")
    for x in (4.05, 9.0):
        c.segment((x, 0.3), (x, 7.4), color="light", width=0.6)
    # the glass
    c.polygon([(1.07, 1.65), (3.03, 1.65), (3.2, 4.6), (0.9, 4.6)], color=None, fill=tint("#3B82F6", 0.86), layer=FILL)
    c.path([(0.78, 6.1), (1.05, 1.6), (3.05, 1.6), (3.32, 6.1)], color="ink", width=1.4)
    c.path([(0.88, 4.6), (3.22, 4.6)], color="#3B82F6", width=1.0)
    lines(c, 2.05, 1.05, "ethanol, 25 °C", color="muted")
    # the crowd
    places = (((5.35, 5.75), 20, 10, 0, 100), ((7.75, 5.7), 200, 35, 120, 250), ((6.55, 3.85), 95, -20, 240, 160), ((5.2, 1.85), 310, 60, 0, 20), ((7.9, 1.9), 150, -45, 120, 100))
    for (x, y), turn, tilt, twist, way in places:
        molecule(c, ETHANOL, turn=turn, tilt=tilt, scale=0.42, at=(x, y), xyz=ethanol(twist))
        d = np.array([math.cos(math.radians(way)), math.sin(math.radians(way))])
        c.arrow((x, y) + 0.75 * d, (x, y) + 1.25 * d, color="#B45309", width=1.0)
    # the nine lines
    card(c, 9.25, 0.75, 13.3, 6.75, color="ink", fill=tint("#D97706", 0.92))
    xyz = ethanol()
    for i, p in enumerate(xyz):
        y = 6.3 - 0.62 * i
        c.text((9.6, y), STRUT + r"\texttt{%s}" % ("CCOHHHHHH"[i]), pos="right", gap=0)
        for j in range(3):
            c.label((11.05 + 1.05 * j, y), f"{p[j]:.2f}".replace("-0.00", "0.00"), pos="left", gap=0)
    assert len(xyz) == 9
