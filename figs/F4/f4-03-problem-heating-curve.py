"""F4, Chapter 3, fig:sal-problem-curve. The mass of 10 mg of copper(II) sulfate pentahydrate on heating. The two steps of
14.0 percent and their temperatures are those of refs/ferchaud2012.yaml. The shape of each step is a smooth line of ours."""

import numpy as np
from _f4_tags import COUNT, MARK

from chb.figlib import WIDE, figure

STEPS = ((30.0, 58.0, 1.40), (65.0, 94.0, 1.40))      # from, to in degrees Celsius, and the loss in mg


def mass(t):
    """The mass in mg at t degrees: level, step, level, step, level."""
    m = 10.0
    for t0, t1, loss in STEPS:
        s = np.clip((t - t0) / (t1 - t0), 0, 1)
        m -= loss * s * s * (3 - 2 * s)
    return m


assert abs(mass(61.0) - 8.6) < 1e-9 and abs(mass(120.0) - 7.2) < 1e-9


@figure("f4-03-problem-heating-curve", size=(WIDE, 2.35), aspect="auto", kind="graph",
        alt="The mass of a sample in mg against the temperature in degrees Celsius, from 20 to 150. It starts at 10.0 mg, falls "
            "between 30 and 58 degrees to 8.6 mg, stays level, falls between 65 and 94 degrees to 7.2 mg, and stays level to "
            "150 degrees.")
def problem_heating_curve(c):
    c.view(8, 164, 5.9, 11.1)
    c.axes(20, 150, 6.5, 10.5, xlabel=r"\text{°C}", ylabel=r"\text{mass in mg}", xticks=(30, 58, 94, 120, 150), yticks=(7, 8, 9, 10),
           origin=(20, 6.5), over=0.2)
    for m in (10.0, 8.6, 7.2):
        c.segment((20, m), (150, m), color="muted", width=0.6, dash="dashed")
    c.function(mass, 20, 150, color=MARK, width=2.0)
    for m, words in ((10.0, "10.0 mg"), (8.6, "8.6 mg"), (7.2, "7.2 mg")):
        c.text((149, m + 0.27), words, pos="left", gap=0, color=COUNT)
