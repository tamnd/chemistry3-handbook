"""P1, Chapter 11, fig:sha-in-an-electric-field. Polar molecules between two plates, without and with a voltage.

The angles come from chance with a fixed seed. With a voltage the turn is drawn far too strong: the text has the true size.
"""


import numpy as np

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

PLACES = [(x + (0.28 if row % 2 else -0.28), y) for row, y in enumerate((0.9, 2.3, 3.7)) for x in (1.35, 3.0, 4.65)]
SEED = 37
RND = np.random.default_rng(SEED)
FREE = RND.uniform(0, 360, 9)
HELD = RND.normal(0, 38, 9)
# The kick of the heat against the pull of the plates, in the text: 1.85 D in a million volts per metre at 298 K.
assert round(1.85 * 3.33564e-30 * 1e6 / (1.380649e-23 * 298.15), 4) == 0.0015
assert np.cos(np.radians(HELD)).mean() > 0.7 and abs(np.cos(np.radians(FREE)).mean()) < 0.12


@figure("p1-11-in-an-electric-field", size=(WIDE, 2.1), panels=2, kind="particles",
        alt="Nine water molecules between two metal plates. Without a voltage they point in all directions. With a voltage "
            "the hydrogen side of most of them points to the negative plate and the oxygen side to the positive plate. An arrow on each molecule shows its direction.")
def in_an_electric_field(off, on):
    for c, angles, signs in ((off, FREE, ("", "")), (on, HELD, ("+", "-"))):
        c.view(-0.8, 6.8, -0.1, 4.7)
        for x, s in ((0, signs[0]), (6, signs[1])):
            c.polygon([(x - 0.12, 0.1), (x + 0.12, 0.1), (x + 0.12, 4.5), (x - 0.12, 4.5)], fill="light", width=0.9)
            for y in (0.8, 2.3, 3.8) if s else ():
                c.label((x, y), s, pos="left" if x == 0 else "right", gap=4)
        for (x, y), a in zip(PLACES, angles, strict=True):
            ch.molecule(c, (x, y), "H2O", r=0.35, turn=a + TURN, show="none")
            dx, dy = np.cos(np.radians(a)), np.sin(np.radians(a))
            c.arrow((x - 0.55 * dx, y - 0.55 * dy), (x + 0.75 * dx, y + 0.75 * dy), color="accent", width=1.4)
    off.caption = "no voltage"
    on.caption = "with a voltage (simulated, not to scale)"


TURN = 90                                                   # turns the two H to the side of the negative plate
