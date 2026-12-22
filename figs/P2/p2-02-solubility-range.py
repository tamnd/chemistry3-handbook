"""P2, Chapter 2, fig:sol-solubility-range. From silver chloride to sugar on a log axis: a million in between."""

import math

from _p2_02 import MARK, SOLID, SUGAR

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

RT = 8.314462618 * 298.15 / 1000
# silver chloride from the Gibbs energies of thermo/nbs270.yaml: Ag+ 77.11, Cl- -131.23, AgCl -109.79 kJ/mol
AGCL = math.exp(-(77.11 - 131.23 + 109.79) / (2 * RT)) * (107.868 + 35.45) / 10
assert round(AGCL, 5) == 0.00019
ROWS = (("silver chloride", AGCL), ("barium sulfate", 0.00031), ("barium carbonate", 0.0014), ("magnesium carbonate", 0.0106),
        ("calcium hydroxide", 0.160), ("calcium sulfate", 0.209), ("baking soda", 10.3), ("washing soda, dry", 30.7),
        ("table salt", 36.0), ("sugar", 200))
assert 1.0e6 < 200 / AGCL < 1.1e6


@figure("p2-02-solubility-range", size=(FULL, 3.0), kind="graph",
        alt="Ten bars on a log axis of grams in 100 grams of water. Silver chloride is at 0.00019, barium sulfate at "
            "0.00031, barium carbonate at 0.0014, magnesium carbonate at 0.011, calcium hydroxide and calcium sulfate "
            "near 0.2, baking soda at 10, washing soda at 31, table salt at 36 and sugar at 200.")
def solubility_range(c):
    f = pl.Frame(c, (-4, 3), (0, 10), box=(0, 0, 10.6, 6.2))
    marks = range(-4, 4)
    f.axes("\\text{grams in 100 g of water}", "", xticks=marks, yticks=[],
           xticklabels=["0.0001", "0.001", "0.01", "0.1", "1", "10", "100", "1000"])
    for k, (name, g) in enumerate(ROWS):
        y = 9.5 - k
        a, b = f(-4, y - 0.3), f(math.log10(g), y + 0.3)
        c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color="ink", width=0.5, fill=SUGAR if name == "sugar" else SOLID)
        c.text((-0.2, f(0, y)[1]), name, pos="left", gap=0)
    for g in (0.1, 1):
        c.segment(f(math.log10(g), 0), f(math.log10(g), 10), color=MARK, width=0.9, dash="dashed")
