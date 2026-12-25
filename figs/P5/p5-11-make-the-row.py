"""P5, Chapter 11, fig:pes-make-the-row. Three ions with three lengths, and the row that each of them leaves."""

import numpy as np
from _p5 import GREY, LOST, STRUT, page
from _p5_11 import MASS, mean_steps, share

from chb.figlib import FULL, figure

SPRING = 2131                               # the mean of the two wavenumbers of the second band, per centimetre


@figure("p5-11-make-the-row", size=(FULL, 3.0), kind="energy-profile",
        alt="Three columns for an ion that is longer by 2, 5 and 8 picometres. Above, the valley of the ion moves away from a dashed upright line at the length of the "
            "molecule. Below, the row of lines grows from one tall line to five lines.")
def rows(c):
    page(c, FULL, 3.0)
    for k, d in enumerate((2, 5, 8)):
        x0 = 0.15 + 4.5 * k
        c.rounded_rect(x0, 0.05, x0 + 4.2, 6.75, 0.12, color=GREY, width=0.7, fill="white")

        def x(r, x0=x0):
            return x0 + 1.35 + 0.115 * r

        c.path([(x(r), 4.0 + 0.0075 * r * r) for r in np.linspace(-9, 9, 50)], color="light", width=1.4)
        c.path([(x(r), 4.0 + 0.0075 * (r - d)**2 + 0.75) for r in np.linspace(d - 10, d + 10, 50)], color=LOST, width=1.8)
        c.segment((x(0), 3.85), (x(0), 5.75), dash="dashed", width=1.1)
        c.point((x(d), 4.75), color=LOST)
        c.text((x0 + 2.1, 6.4), STRUT + f"longer by {d} pm")
        m = mean_steps(MASS, SPRING, d)
        c.text((x0 + 2.1, 3.35), rf"$\bar v = {m:.2f}$")
        c.segment((x0 + 0.3, 0.7), (x0 + 3.9, 0.7), width=0.9)
        for v in range(6):
            if share(m, v) > 0.005:
                c.segment((x0 + 0.6 + 0.58 * v, 0.7), (x0 + 0.6 + 0.58 * v, 0.7 + 2.3 * share(m, v)), color=LOST, width=2.4)
            c.text((x0 + 0.6 + 0.58 * v, 0.68), f"{v}", pos="below", size="small", gap=1)
    c.text((13.35, 7.25), STRUT + "calculated with the simple sum", pos="left", color="mutedtext", gap=0)
    c.text((0.15, 7.25), STRUT + "grey: molecule, dark: ion", pos="right", color="mutedtext", gap=0)

