"""P2, Chapter 1, fig:eqp-extent-lines. The amounts of the substances of the glass against the extent."""

from _p2_01 import ACID, CO2, LEFT, RIGHT, SALT, SODA, XI, molar

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import physics as ph

ALT = ("A graph of the amounts in mmol against the extent from 0 to 40 mmol. Baking soda falls from 119 to 0 and citric "
       "acid from 40 to 0. Carbon dioxide and water rise together from 0 to 119, and sodium citrate from 0 to 40. "
       "A dashed line at 23 mmol cuts them at 51, 17, 68 and 23.")
END = 1000 * XI                                                              # mmol
NOW = 1000 * 3.0 / molar("CO2") / 3


def amount(species, xi):
    if species in LEFT:
        return LEFT[species] * (END - xi)
    return RIGHT[species] * xi


assert [round(amount(s, NOW)) for s in ("NaHCO3", "C6H8O7", "CO2", "Na3C6H5O7")] == [51, 17, 68, 23]
assert round(amount("NaHCO3", NOW) * molar("NaHCO3") / 1000, 1) == 4.3


@figure("p2-01-extent-lines", size=(FULL, 3.2), aspect="auto", alt=ALT, kind="graph")
def extent_lines(c):
    f = ph.Frame(c, (0, 46), (0, 125))
    f.axes("\\xi", "n", "mmol", "mmol", xticks=range(0, 41, 10), yticks=range(0, 121, 20), over=(1.5, 5))
    c.segment((NOW, 0), (NOW, 125), color="muted", width=0.8, dash="dashed")
    for s, colour in (("NaHCO3", SODA), ("C6H8O7", ACID), ("CO2", CO2), ("Na3C6H5O7", SALT)):
        f.curve(lambda x, s=s: amount(s, x), 0, END, color=colour, n=2)
        f.point(NOW, amount(s, NOW), color=colour)
    c.text((8.6, 100), "baking soda, slope −3", pos="right", color=SODA, halo=True)
    c.text((1.2, 47), "citric acid, slope −1", pos="right", color=ACID, halo=True)
    c.label((40.4, 114), ch.tex("CO2"), pos="right", color=CO2, halo=True)
    c.text((40.4, 106), "slope +3", pos="right", color=CO2)
    c.text((40.4, 36), "citrate", pos="right", color=SALT, halo=True)
    c.text((40.4, 28), "slope +1", pos="right", color=SALT)
    c.text((NOW, 114), "3.0 g of gas have left", pos="left", color="muted", halo=True)
