"""P1, Chapter 13, fig:gas-problem-unknown-gas. The mass of a flask with a gas at five pressures. The numbers are made up."""

import numpy as np
from _p1_13 import AIR

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

P = np.array([20, 40, 60, 80, 100])                     # kPa
MASS = np.array([154.85, 155.48, 156.14, 156.77, 157.43])                        # g, flask and gas
VOLUME, T, R = 2.00, 298.15, 8.314462618                # L, K, J/(mol K)
LINE = ph.linear_fit(P, MASS)
assert abs(LINE.slope - 0.03225) < 1e-6 and round(LINE.intercept, 2) == 154.2
assert abs(LINE.slope * R * T / VOLUME - 39.95) < 0.1   # argon


@figure("p1-13-problem-unknown-gas", size=(FULL, 2.6), kind="graph",
        alt="A graph of the mass of a flask with its gas against the pressure. Five points: 154.85 g at 20 kPa, 155.48 g "
            "at 40, 156.14 g at 60, 156.77 g at 80 and 157.43 g at 100 kPa. The mass axis begins at 154 g.")
def unknown_gas(c):
    f = ph.Frame(c, (0, 112), (154, 158), box=(0, 0, 24, 11))
    f.axes("p", r"\mathrm{mass}", "kPa", "g", xticks=[0, 20, 40, 60, 80, 100], yticks=[154, 155, 156, 157, 158], grid=True)
    c.points(list(f.pts(P, MASS)), color=AIR, r=2.6)
    for p, m in zip(P, MASS, strict=True):
        x, y = f(p, m)
        c.text((x + 0.4, y - 0.75), f"{m:.2f} g", pos="right")
