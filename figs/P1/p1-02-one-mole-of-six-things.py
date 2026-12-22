"""P1, Chapter 2, fig:mol-one-mole-of-six-things. One mole of six things as cubes, drawn to one scale."""

from _p1_02 import DENSITY, EURO1, MOLE

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them

FILL = {"water": tint("#1D6FB8", 0.72), "salt": "white", "sugar": tint("#B45309", 0.9), "baking soda": tint("ink", 0.93),
        "iron": tint("ink", 0.55), "copper": tint("#B45309", 0.45)}
SLANT = 0.32                                      # the part of an edge that goes to the right and up
COIN = 2.325                                      # cm, the diameter of a coin of one euro


@figure("p1-02-one-mole-of-six-things", size=(FULL, 2.0), kind="drawing",
        alt="Six cubes on a table, drawn to one scale beside a coin. Water 18.0 g and 2.6 cm, salt 58.4 g and 3.0 cm, "
            "sugar 342.3 g and 6.0 cm, baking soda 84.0 g and 3.4 cm, iron 55.8 g and 1.9 cm, copper 63.5 g and 1.9 "
            "cm. Each cube has the same number of units.")
def six_things(c):
    x = 0.0
    for name, mass in MOLE.items():
        a = (mass / DENSITY[name]) ** (1 / 3)
        d, wide = SLANT * a, max((1 + SLANT) * a, 4.1)
        x0 = x + (wide - a - d) / 2
        c.polygon([(x0, 0), (x0 + a, 0), (x0 + a, a), (x0, a)], fill=FILL[name], width=0.8)
        c.polygon([(x0, a), (x0 + a, a), (x0 + a + d, a + d), (x0 + d, a + d)], fill=FILL[name], width=0.8)
        c.polygon([(x0 + a, 0), (x0 + a + d, d), (x0 + a + d, a + d), (x0 + a, a)], fill=FILL[name], width=0.8)
        c.text((x + wide / 2, a + d + 0.75), f"{mass:.1f} g")
        c.text((x + wide / 2, -0.8), name)
        x += wide + 0.45
    c.circle((x + COIN / 2 + 0.3, COIN / 2), COIN / 2, fill=tint(EURO1, 0.62), color="ink", width=0.8)
    c.text((x + COIN / 2 + 0.3, -0.8), "coin", color="mutedtext")
    c.segment((-0.3, 0), (x + COIN + 0.8, 0), color="muted", width=0.6)
