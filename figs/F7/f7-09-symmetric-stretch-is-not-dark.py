"""F7, Chapter 9, fig:see-not-dark. Both bonds get longer, in water and in carbon dioxide."""

import numpy as np
from _f7 import page
from _f7_08 import WATER, ball_and_stick
from _f7_09 import INFRARED, LINE, STICKS, formula, pull

from chb.figlib import FULL, figure


@figure("f7-09-symmetric-stretch-is-not-dark", size=(FULL, 2.6), kind="drawing",
        alt="Water and carbon dioxide, each with short bonds and with long bonds. In water the dipole arrow points from the oxygen atom toward the hydrogen atoms, and it is longer when the bonds are long. In carbon dioxide there is no arrow in either picture.")
def both(c):
    page(c, FULL, 2.6)
    for x0, name in ((0, "H2O"), (6.73, "CO2")):
        c.label((x0 + 3.36, 6.2), formula(name), pos="center")
        for k, (long, words) in enumerate(((0.85, "bonds short"), (1.25, "bonds long"))):
            x = x0 + 1.55 + (3.5 if name == "H2O" else 3.3) * k + (0.05 if name == "CO2" else 0)
            places = long * np.array(WATER if name == "H2O" else LINE)
            symbols = ["O", "H", "H"] if name == "H2O" else ["C", "O", "O"]
            weight = np.array([-2, 1, 1]) if name == "H2O" else np.array([2, -1, -1])
            m = weight @ places
            ball_and_stick(c, (0, 0, 1.0 if name == "H2O" else 0.88, (x, 3.9)), symbols, places, STICKS, size=1.1)
            if name == "H2O":
                assert abs(m[2]) > 0.9 and abs(m[1]) < 1e-9
                pull(c, (x + 1.4, 3.6), (0, 1), 1.0 * m[2])
            else:
                assert abs(m).max() < 1e-9
                pull(c, (x, 2.9), (1, 0), 0)
            c.text((x, 1.75), words, size="small", color="mutedtext")
        c.text((x0 + 3.36, 0.75), "The arrow changes: a band." if name == "H2O" else "Nothing changes: no band.", color=INFRARED if name == "H2O" else "ink")
    c.segment((6.73, 0.5), (6.73, 6.4), color="light", width=1.0)
