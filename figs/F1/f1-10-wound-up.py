"""F1, Chapter 10, fig:wav-wound-up. The tip of a sum of two arrows, seen by runners at 3, 4 and 5 turns in a second."""

import numpy as np

from _f1_10 import FIRST, SECOND, SUM, TURN

from chb.figlib import FULL, figure

T = np.arange(4000) / 4000


def seen(trial, t):
    return 2 * np.exp(1j * TURN * (3 - trial) * t) + np.exp(1j * TURN * (5 - trial) * t)


assert [round(abs(np.mean(seen(k, T))), 9) for k in (3, 4, 5, 6)] == [2, 0, 1, 0]


@figure("f1-10-wound-up", size=(FULL, 2.5), panels=3, kind="graph",
        alt="Three planes with a curve and a cross. Runner at 3 Hz: a circle of radius 1 around the point 2, with the cross at 2. Runner at 4 Hz: an oval "
            "around zero, with the cross at zero. Runner at 5 Hz: a circle of radius 2 around the point 1, with the cross at 1.")
def wound_up(*panels):
    for c, trial, colour in zip(panels, (3, 4, 5), (FIRST, SUM, SECOND), strict=True):
        c.fixed = 0.58
        c.grid(-3, 3, -3, 3, step=1, color="light")
        c.path([(-3.2, 0), (3.5, 0)], width=0.6, arrow="->")
        c.path([(0, -3.2), (0, 3.5)], width=0.6, arrow="->")
        z = seen(trial, np.linspace(0, 1, 241))
        c.path(np.stack([z.real, z.imag], axis=1), color=colour, width=1.4)
        z = seen(trial, np.arange(24) / 24)
        c.points([(a.real, a.imag) for a in z], color=colour, r=1.6)
        m = np.mean(seen(trial, T))
        for s in (1, -1):
            c.segment((m.real - 0.28, m.imag - 0.28 * s), (m.real + 0.28, m.imag + 0.28 * s), width=1.8)
        for x in {3: (2,), 4: (1,), 5: (1, 2)}[trial]:
            c.text((x, 0), str(x), pos="below", gap=6, tick=True)
        c.caption = f"runner at {trial} Hz"
        c.view(-3.3, 3.7, -3.3, 3.6)
