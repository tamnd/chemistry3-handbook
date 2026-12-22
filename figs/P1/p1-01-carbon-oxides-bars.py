"""P1, Chapter 1, fig:ato-carbon-oxides-bars. The oxygen that goes with one gram of carbon in two gases."""

from _p1_01 import FACE, OXYGEN

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them


@figure("p1-01-carbon-oxides-bars", size=(FULL, 1.75), kind="graph",
        alt="Two pairs of bars. Carbon monoxide has 1.000 g of carbon and 1.332 g of oxygen. Carbon dioxide has 1.000 g of "
            "carbon and 2.664 g of oxygen, a bar exactly twice as long. Beside each is one molecule.")
def carbon_oxides(c):
    u = 2.9
    for y, name, words, tex in ((2.2, "CO", "carbon monoxide", "1.332"), (0.4, "CO2", "carbon dioxide", "2.664")):
        assert f"{OXYGEN[name]:.3f}" == tex
        c.text((-0.3, y + 0.5), words, pos="left")
        c.path([(0, y), (u, y), (u, y + 1), (0, y + 1)], closed=True, fill=FACE["C"], width=0.7)
        c.text((u / 2, y + 0.5), "1.000 g C", color="white")
        n = round(OXYGEN[name] / OXYGEN["CO"])
        for k in range(n):
            a = u + 0.25 + k * OXYGEN["CO"] * u
            c.path([(a, y), (a + OXYGEN["CO"] * u, y), (a + OXYGEN["CO"] * u, y + 1), (a, y + 1)], closed=True, fill=FACE["O"],
                   width=0.7)
        for k in range(n):
            c.text((u + 0.25 + (k + 0.5) * OXYGEN["CO"] * u, y + 0.5), "1.332 g O", halo=False)
        c.text((u + 0.25 + OXYGEN["CO2"] * u + 0.3, y + 0.5), f"{tex} g", pos="right")
        ch.molecule(c, (14.7, y + 0.5), name, r=0.42)
