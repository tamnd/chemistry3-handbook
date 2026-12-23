"""P4, Chapter 10, fig:whl-light. One portion of light opens one molecule of bromine."""

from _p4_10 import WIDE, gas, math, np, page, pt, way

from chb.figlib import figure

COLOURS = "real"
LIGHT = "#0F766E"
pt.conserved({"Br2": 1}, {"Br": 2})


@figure("p4-10-light-starts-it", size=(WIDE, 1.75), aspect="auto", kind="mechanism",
        alt="A wave of light comes from the left and meets a bromine molecule. Behind it two bromine atoms fly apart, one up and one down, and "
            "each has an electron without a partner.")
def light(c):
    page(c, WIDE, 1.75)
    y = 2.35
    xs = np.linspace(0.3, 2.9, 160)
    c.path([(x, y + 0.24 * math.sin(2 * math.pi * (x - 0.3) / 0.52)) for x in xs], color=LIGHT, width=1.5)
    c.arrow((2.9, y), (3.5, y), color=LIGHT, width=1.5)
    c.text((1.6, y - 0.75), "light", pos="center", color=LIGHT)
    gas(c, 4.5, y, "Br2", r=0.42)
    c.text((4.5, y - 0.95), "one molecule", pos="center")
    way(c, (5.6, y), (6.5, y), color="ink", width=1.3)
    for s in (1, -1):
        gas(c, 7.4, y + s * 0.85, "Br", r=0.42)
        way(c, (7.95, y + s * 1.05), (8.8, y + s * 1.45), width=1.2)
    c.text((8.3, y), "two carriers", pos="right", gap=0)
