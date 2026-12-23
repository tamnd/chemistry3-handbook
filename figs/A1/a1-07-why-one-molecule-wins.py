"""A1, Chapter 7, fig:edt-why-one. Six small partners in thin water, and the same six groups on one chain."""

import math

from _a1_07 import CLAW, STRUT, box, claw, metal, page
from _a1_07 import CA as N_FILL

from chb.figlib import FULL, figure
from chb.figlib.tikz import tint

FREE = (("O", 0.7, 5.0), ("N", 5.6, 4.7), ("O", 5.55, 2.2), ("O", 3.0, 0.75), ("N", 0.75, 1.3), ("O", 2.55, 5.05))


@figure("a1-07-why-one-molecule-wins", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="Two boxes with one metal ion each, and two nitrogens and four oxygens. Left, the six are separate partners that drift away from the ion in different directions. "
            "Right, they hang on one chain. One of them has slipped, and it is still beside the ion.")
def wins(c):
    page(c, FULL, 2.75)
    box(c, 0.08, 0.2, 6.35, 5.65, "six small partners")
    box(c, 7.1, 0.2, 13.38, 5.65, "one chain")
    assert sorted(k for k, *_ in FREE) == ["N"] * 2 + ["O"] * 4
    metal(c, 3.15, 2.95, "Ca", 0.5, "\\mathrm{M}")
    for k, x, y in FREE:
        c.circle((x, y), 0.27, n=30, fill=tint(N_FILL, 0.8) if k == "N" else "white", color=CLAW, width=1.6)
        c.text((x, y), k)
        d = math.dist((x, y), (3.15, 2.95))
        u, v = (x - 3.15) / d, (y - 2.95) / d
        c.arrow((x - 1.0 * u, y - 1.0 * v), (x - 0.38 * u, y - 0.38 * v), color="muted", width=0.9)
    x, y, r = 10.24, 2.95, 1.75
    claw(c, x, y, r, "\\mathrm{M}", slip=1)
    c.text((x, 0.62), STRUT + "slipped, but still near", color="mutedtext")
    c.arrow((x - 2.05, 1.0), (x - 1.42, 2.62), color="muted", width=1.0)
