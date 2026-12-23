"""S15, Chapter 3, fig:tbl-mass-against-volume. The mass of one mole against its volume for nine substances, with the lines of the densities of water and gold."""

from _s15 import MARK, ONE, WATER, page
from _s15_03 import TEN

from chb.figlib import FULL, figure

SIDES = {"water": "above right", "salt": "right", "baking soda": "below", "chalk": "above", "sulfur": "above right", "aluminium": "left", "iron": "right",
         "copper": "above right", "gold": "right"}
X, Y = lambda v: 1.5 + 0.235 * v, lambda m: 1.2 + 0.0247 * m      # cm on the page for mL and for g


def frame(c):
    """The axes with their grid: gram up, millilitre to the right."""
    for v in range(0, 46, 5):
        c.segment((X(v), Y(0)), (X(v), Y(210)), color="light", width=0.5)
        c.text((X(v), Y(0) - 0.12), str(v), pos="below", gap=1)
    for m in range(0, 211, 30):
        c.segment((X(0), Y(m)), (X(45), Y(m)), color="light", width=0.5)
        c.text((X(0) - 0.1, Y(m)), str(m), pos="left", gap=1)
    c.arrow((X(0), Y(0)), (X(46.5), Y(0)), width=1.0)
    c.arrow((X(0), Y(0)), (X(0), Y(218)), width=1.0)
    c.text((X(22.5), 0.25), "volume of one mole, mL")
    c.text((X(0) - 0.1, Y(226)), "mass of one mole, g", pos="right")


@figure("s15-03-mass-against-volume", size=(FULL, 2.95), kind="graph",
        alt="A graph with the volume of one mole in mL to the right and the mass of one mole in g up. Points: water 18, 18; salt 27, 58; baking soda 38, 84; chalk 37, 100; sulfur 15, 32; aluminium 10, 27; iron 7, 56; copper 7, 64; gold 10, 197. Two dashed lines from the corner are the densities of water and of gold. An arrow at the edge says that sugar lies at 217 mL and 342 g.")
def f(c):
    page(c, FULL, 2.95)
    frame(c)
    c.segment((X(0), Y(0)), (X(45), Y(45 * 0.997)), color=WATER, width=1.0, dash="dashed")
    c.segment((X(0), Y(0)), (X(210 / 19.3), Y(210)), color=ONE, width=1.0, dash="dashed")
    c.text((X(33.5), Y(26)), "density of water", color=WATER, pos="right", gap=0)
    c.text((X(11.4), Y(172)), "density of gold", color=ONE, pos="right", gap=0)
    for name, side in SIDES.items():
        m, d = TEN[name]
        c.circle((X(m / d), Y(m)), 0.085, width=0.8, fill="ink")
        c.text((X(m / d), Y(m)), name, pos=side, gap=5)
    c.arrow((X(41), Y(196)), (X(45), Y(207)), color=MARK, width=1.1)
    c.text((X(40.6), Y(193)), "to sugar: 217 mL, 342 g", pos="left", gap=0, color=MARK)
