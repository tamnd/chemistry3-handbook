"""P5, Chapter 11, fig:pes-ears. Two drawings of the two lone pairs of water."""

from _p5 import GREY, STRUT, atom, page, says, tint
from _p5_11 import lobe, oval, panel

from chb.figlib import FULL, figure

EAR, ACROSS, FLAT = "#1D4ED8", "#7E22CE", "#0F766E"


def water(c, x, y):
    """Water in a level plane, seen a little from above. The two hydrogen atoms point to the right."""
    c.polygon([(x - 1.75, y - 0.5), (x + 1.05, y - 0.5), (x + 1.75, y + 0.5), (x - 1.05, y + 0.5)], fill=tint(GREY, 0.9), color="light", width=0.6)
    for p in ((x + 0.55, y - 0.36), (x + 0.95, y + 0.34)):
        c.segment((x, y), p, color=GREY, width=2.2)
        atom(c, *p, "H", r=0.17)


def cloud(c, points, colour):
    c.polygon(points, fill=tint(colour, 0.72), color=colour, width=1.0)


@figure("p5-11-rabbit-ears-or-not", size=(FULL, 2.3), kind="orbital",
        alt="Left: a molecule of water in a level plane with two equal clouds at the oxygen atom that point up and down away from the hydrogen atoms, like ears. Right: two "
            "pictures with a plus between them, one cloud above and below the plane, and one cloud in the plane away from the hydrogen atoms.")
def ears(c):
    page(c, FULL, 2.3)
    panel(c, 0.05, 0.05, 4.4, 5.1, "two equal ears")
    panel(c, 4.85, 0.05, 13.4, 5.1, "two different clouds")
    x, y = 2.35, 2.75
    water(c, x, y)
    cloud(c, lobe(x, y, 1.6, 0.75, 125), EAR)
    cloud(c, lobe(x, y, 1.6, 0.75, 235), EAR)
    atom(c, x, y, "O", r=0.24)
    x = 7.0
    water(c, x, y)
    cloud(c, lobe(x, y, 1.45, 0.8, 90), ACROSS)
    cloud(c, lobe(x, y, 1.45, 0.8, 270), ACROSS)
    atom(c, x, y, "O", r=0.24)
    c.text((7.0, 0.5), STRUT + "across the plane", color=ACROSS)
    c.text((9.15, y), "$+$", size="large")
    x = 11.4
    water(c, x, y)
    cloud(c, oval(x - 0.78, y, 0.82, 0.36), FLAT)
    atom(c, x, y, "O", r=0.24)
    c.text((11.3, 0.5), STRUT + "in the plane", color=FLAT)
    c.text((2.35, 0.5), STRUT + "one shape, twice", color=EAR)
    says(c, 13.2, 4.75, "drawn")
