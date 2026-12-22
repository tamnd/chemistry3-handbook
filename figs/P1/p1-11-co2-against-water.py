"""P1, Chapter 11, fig:sha-co2-against-water. Two molecules with two polar bonds each, and the sum of their arrows."""

import numpy as np
from _p1_11c import BOND, WATER

from chb.figlib import WIDE, domains, figure, molecules

CO2 = molecules.structure("structures/carbon-dioxide.yaml")
assert np.linalg.norm(domains.dipole(CO2, {(1, 2): 1.0, (3, 2): 1.0})) < 1e-9


@figure("p1-11-co2-against-water", size=(WIDE, 2.0), panels=2, share=False, kind="molecule-3d",
        alt="Carbon dioxide is straight. Its two arrows point from each oxygen to the carbon, against each other, and their "
            "sum is zero. Water is bent. Its two arrows point from the oxygen to each hydrogen, and their sum is a thick "
            "arrow of 1.85 debye down the middle.")
def co2_against_water(a, b):
    domains.molecule(a, CO2, scale=1.0, lobes=(), arrows={(1, 2): 1.6, (3, 2): 1.6}, debye=0.6, gap=0.62)
    a.text((0, -0.75), "sum 0", pos="center", color="accent")
    a.caption = "carbon dioxide"
    domains.molecule(b, WATER, scale=1.0, lobes=(), arrows={(1, 2): BOND, (1, 3): BOND}, total=True, debye=0.6, gap=0.55)
    b.caption = "water"
    b.text((0.0, -1.95), "sum 1.85 D", pos="center", color="accent")
