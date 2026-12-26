"""F7, Chapter 9, fig:see-light-pulls. The field of light on water along x, y and z."""

import numpy as np
from _f7 import page, row
from _f7_08 import WATER, X, Y, Z, ball_and_stick, counted
from _f7_09 import held

from chb.figlib import FULL, figure

COUNT = {0: "no vibration", 1: "one vibration", 2: "two vibrations"}


@figure("f7-09-light-pulls-three-ways", size=(FULL, 2.7), kind="drawing",
        alt="Water three times in the field of light. With the field along x, toward the reader, the hydrogen atoms are pulled to the reader and the oxygen atom away. The row is B1, and water has no vibration of this row. With the field along y the hydrogen atoms go to the right and the oxygen atom to the left. The row is B2, with one vibration. With the field along z the hydrogen atoms go up and the oxygen atom goes down. The row is A1, with two vibrations.")
def pulls(c):
    page(c, FULL, 2.7)
    home, vib = held("C2v"), counted("C2v", WATER)["rows"][3]
    for k, (name, color) in enumerate((("x", X), ("y", Y), ("z", Z))):
        x = 2.25 + 4.48 * k
        e = np.eye(3)[k]
        ball_and_stick(c, (14, 12, 1.35, (x + 0.35, 3.5)), ["O", "H", "H"], WATER, [(0, 1), (0, 2)], [-e, 0.5 * e, 0.5 * e], 1.1, size=1.4, width=2.2)
        start, long = (x - 1.6, 5.35), 0.95
        if name == "x":
            c.arrow((start[0] + 0.35, start[1] + 0.2), (start[0] - 0.15, start[1] - 0.35), color=color, width=3.0)
        else:
            c.arrow(start if name == "y" else (start[0], start[1] - 0.35), (start[0] + long, start[1]) if name == "y" else (start[0], start[1] + long - 0.35), color=color, width=3.0)
        c.text((x + 0.55, 6.4), f"field along {name}", color=color)
        r = next(q for q, v in home.items() if name in v)
        c.label((x + 0.35, 1.3), row(r), pos="center")
        c.text((x + 0.35, 0.65), COUNT[vib.get(r, 0)], size="small")
    assert [vib.get(r, 0) for r in ("B1", "B2", "A1")] == [0, 1, 2]
