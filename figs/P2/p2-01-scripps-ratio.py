"""P2, Chapter 1, fig:eqp-scripps-ratio. Oxygen against carbon dioxide, with the lines that the balanced equations give."""

import numpy as np
from _p2_01 import ACID, MARK, OXYGEN, SODA
from _p2_01_air import CO2, EVEN, O2, PETROL, SLOPE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

FUELS = (("carbon, 1", 1.0, MARK, "dashdotted"), ("petrol, 1.56", PETROL, SODA, "dashed"), ("methane, 2", 2.0, ACID, "solid"))
ALT = ("A graph of the change of oxygen against the change of carbon dioxide, both in ppm of the air since 2000. Three lines start "
       "at zero and fall: carbon with slope minus 1, petrol with minus 1.56, methane with minus 2. The 13 yearly means "
       "of Mauna Loa lie on a line of slope minus 2.18, below all three. In 2024 they are at 55 and minus 118.")


@figure("p2-01-scripps-ratio", size=(FULL, 3.3), aspect="auto", alt=ALT, kind="graph")
def scripps_ratio(c):
    f = ph.Frame(c, (0, 72), (-125, 5))
    f.axes(r"\Delta\,\mathrm{CO_2}", r"\Delta\,\mathrm{O_2}", "ppm", "ppm", xticks=range(10, 61, 10), yticks=range(-120, 1, 20), over=(2, 5), xat=0)
    for name, slope, colour, dash in FUELS:
        f.curve(lambda x, s=slope: -s * x, 0, 56, color=colour, dash=dash)
        c.text(f(56, -56 * slope), name, pos="right", color=colour, gap=4)
    x, y = CO2[EVEN], O2[EVEN]
    c.points(f.pts(x, y), color=OXYGEN, r=2.4)
    c.text(f(56, -118), "the air, 2.18", pos="right", color=OXYGEN, gap=4, halo=True)
    c.text(f(2, -110), "Mauna Loa, 2000 to 2024", pos="right", color=OXYGEN, gap=0)
    assert SLOPE < -2 and np.all(np.diff(x) > 0)
