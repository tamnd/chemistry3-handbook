"""P7, Chapter 11, fig:imp-fast-and-slow-wave. Twelve charges at three frequencies."""

import math

from _p7 import electron, ion, liquid, page, plate
from _p7_11 import LAYER, STEP, STRUT, VOLTAGE, WATER

from chb.figlib import FULL, figure

CASES = ((3400, (5,)), (310, (0, 2, 4, 7, 9, 11)), (28, tuple(k for k in range(12) if k != 6)))      # Hz and the charges that cross


def share(nu):
    """How many of twelve charges cross, from the heights of the two currents 1 / R and omega C."""
    x = 2 * math.pi * nu * STEP * LAYER
    return round(12 / (1 + x))


assert [share(nu) for nu, _ in CASES] == [1, 6, 11] == [len(k) for _, k in CASES]


@figure("p7-11-fast-and-slow-wave", size=(FULL, 2.75), kind="particles",
        alt="Three times a metal with twelve electrons at its skin. At 3400 hertz eleven of them stay and have a positive ion in front of them, and one crosses to a partner in the liquid. "
            "At 310 hertz six stay and six cross. At 28 hertz one stays and eleven cross.")
def twelve(c):
    page(c, FULL, 2.75)
    for n, (nu, cross) in enumerate(CASES):
        x = 0.3 + 4.45 * n
        liquid(c, x + 1.1, 1.45, x + 3.95, 6.6)
        plate(c, x, 1.45, x + 1.1, 6.6)
        for k in range(12):
            y = 1.7 + 0.42 * k
            electron(c, x + 0.9, y)
            if k in cross:
                c.arrow((x + 1.05, y), (x + 2.75, y), color=VOLTAGE, width=1.1)
                c.circle((x + 2.95, y), 0.14, color=WATER, width=1.0, fill="white")
            else:
                ion(c, x + 1.32, y, 1, r=0.15)
        c.text((x + 1.97, 1.0), STRUT + r"\textbf{" + f"{nu} Hz" + "}")
        c.text((x + 1.97, 0.5), STRUT + f"{12 - len(cross)} {"stays" if len(cross) == 11 else "stay"}, {len(cross)} cross{'es' if len(cross) == 1 else ''}")
