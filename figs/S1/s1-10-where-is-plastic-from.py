"""S1, Chapter 10, fig:frm-where-is-plastic-from. Oil lies in the small holes of rock deep in the ground. A pump lifts it, and many steps later there is a bottle."""

import random

import numpy as np
from _s1 import CM, Art, box, ground, page, thing
from _s1_10 import GRASS, arrow, pump

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-where-is-plastic-from", size=(FULL, 3.3), kind="drawing",
        alt="A cut through the ground. On top a pump nods on a green field. A pipe goes down from it through brown earth and grey rock into a deep rock "
            "with many small black holes full of oil. An arrow goes from the pump to a red plastic bottle.")
def where_is_plastic_from(c):
    page(c, FULL, 3.3)
    b = (0.05, 0.05, 13.4, CM * 3.3 - 0.05)
    a = ground(c, *b, floor=4.4, wall="#E4F3FA", under="#8A8780")
    x0, x1 = b[0], b[2]
    xs = np.linspace(x0, x1, 60)


    def band(low, high, fill, line):
        """A layer of the ground from one side to the other, with soft waves."""
        y = np.sin(xs * 0.8) * 0.12
        a.shape([*np.stack([xs, low + y], axis=1), *np.stack([xs, high + y], axis=1)[::-1]], fill, line, 1.0)


    band(3.55, 4.3, "#B98A5A", "#7A5632")
    band(2.35, 3.55, "#C9BFAE", "#7F776A")
    band(0.75, 2.35, "#E2C48D", "#8A6D3A")
    a.shape(box(x0, 4.05, x1, 4.55, 0.05), GRASS, None)
    rng = random.Random(5)
    wave = lambda x: 0.12 * np.sin(x * 0.8)
    for i in range(40):
        for j in range(5):
            x, y = 0.3 + 0.33 * i + rng.uniform(-0.08, 0.08), 0.98 + 0.29 * j + rng.uniform(-0.06, 0.06)
            if x < 13.2:
                a.dot((x, y + wave(x)), rng.uniform(0.06, 0.1), "#1E1B18")
    a.stroke([(5.0, 4.6), (5.0, 1.4)], "#46505C", 5.0, soft=False)
    a.stroke([(5.0, 4.6), (5.0, 1.4)], "#1E1B18", 2.0, soft=False)
    pump(Art(c, (3.12, 4.5), 1.3))
    arrow(c, (6.8, 6.0), (9.3, 6.0))
    thing(Art(c, (11.1, 4.6), 1.42), "bottle", "plastic")
