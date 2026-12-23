"""S14, Preface, fig:s14-gas-and-wall. Two formulas that look alike: a gas and a stone."""

from _s14_11 import STRUT, carbon_dioxide, frame, page, quartz

from chb.figlib import FULL, elements, figure

COLOURS = "real"
H = 2.65
GAS = [(0.85, 1.65, 20), (3.1, 2.35, 100), (4.75, 1.5, 150), (1.35, 3.75, 65), (4.45, 3.95, 10), (2.75, 5.3, 135), (5.1, 5.45, 80), (0.9, 5.6, 170)]


@figure("s14-00-gas-and-wall", size=(FULL, H), kind="structure",
        alt="Two squares under the formulas CO2 and SiO2. Left: eight separate molecules of one dark and two red balls, far from each other. Right: a net of rings with "
            "no end. Large silicon balls and small red oxygen balls take turns in it, and the lines go on to the frame.")
def two(c):
    page(c, FULL, H)
    for x, y, turn in GAS:
        carbon_dioxide(c, (0.3 + x, y - 0.3), turn, reach=0.42, r=0.18)
    frame(c, 0.3, 0.75, 5.4, 5.1)
    box = (7.6, 0.75, 5.4, 5.1)
    quartz(c, box, b=1.3, at=(0.45, -0.38))
    frame(c, *box)
    c.label((3.0, 6.3), r"\mathrm{CO_2}", pos="center", size="large")
    c.label((10.3, 6.3), r"\mathrm{SiO_2}", pos="center", size="large")
    c.text((3.0, 0.35), STRUT + "in your breath")
    c.text((10.3, 0.35), STRUT + "in a sandstone wall")
    for name, y in (("C", 4.2), ("O", 3.4), ("Si", 2.6)):
        elements.atom(c, (6.65, y), name, r=0.27 if name == "Si" else 0.22)
