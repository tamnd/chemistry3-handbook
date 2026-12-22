"""F1, Chapter 10, fig:wav-ethanol-groups. The two groups of lines of ethanol on the same scales."""

import numpy as np

from _f1_10 import CARRIER, CH2, CH3, FIRST, J, MHZ, QUARTET, SECOND, TRIPLET, line, span

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert round(J / MHZ, 3) == 0.018


@figure("f1-10-ethanol-groups", size=(FULL, 2.7), kind="spectrum",
        alt="Two enlarged pieces of the spectrum. Left, around 3.645 ppm: four lines with the areas 1, 3, 3 and 1. Right, around 1.175 ppm: three lines "
            "with the areas 1, 2 and 1. Double arrows mark 7.1 Hz between neighbours.")
def ethanol_groups(c):
    for x0, centre, group, colour, areas, middle in ((0, CH2, QUARTET, SECOND, (1, 3, 3, 1), 3.645), (7.7, CH3, TRIPLET, FIRST, (1, 2, 1), 1.175)):
        f = ph.Frame(c, (-20, 20), (0, 0.96), box=(x0, 0, x0 + 6.4, 4.4))
        nu = np.sort(np.concatenate([np.linspace(-20, 20, 300)] + [q - centre + np.linspace(-2, 2, 81) for q, _ in group]))
        c.curve(f.pts(-nu, line(nu + centre).real), color=colour, width=1.2)
        c.path([f(-20, 0), f(20.5, 0)], width=0.8)
        for d in (-0.04, -0.02, 0, 0.02, 0.04):
            x = -((middle + d) * MHZ - CARRIER - centre)
            c.tick(f(x, 0), (0, 1))
            if abs(d) != 0.02:
                c.text(f(x, 0), f"{middle + d:.3f}", pos="below", gap=4, tick=True)
        for (q, _), n in zip(group, areas, strict=True):
            c.text(f(-(q - centre), line(q).real), str(n), pos="above", gap=4, color=colour)
        a, b = -(group[1][0] - centre), -(group[0][0] - centre)
        h = max(line(q).real for q, _ in group) + 0.13
        c.segment(f(b, line(group[0][0]).real + 0.13), f(b, h + 0.03), color="muted", width=0.5)
        span(c, f(a, h), f(b, h), "7.1 Hz")
        c.text((x0 + 3.2, -1.0), "ppm", pos="center", gap=0)
    c.view(-0.4, 14.6, -1.3, 4.9)
