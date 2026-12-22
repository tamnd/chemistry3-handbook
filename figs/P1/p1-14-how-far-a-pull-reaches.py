"""P1, Chapter 14, fig:sti-how-far. What is left of three energies when the distance grows."""

import numpy as np
from _p1_14 import HOT, PULL

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

KINDS = ((1, HOT, "two ions"), (3, PULL, "two dipoles in one line"), (6, "ink", "two clouds that lean"))
LEFT = [round(100 / 2 ** n, 1) for n, _, _ in KINDS]
assert LEFT == [50.0, 12.5, 1.6]


@figure("p1-14-how-far-a-pull-reaches", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph of the energy that is left, in percent of the energy at the start, against the distance from 1 to 4 "
            "times the start. At twice the distance two ions still have 50 percent, two dipoles in one line 12.5 percent, "
            "and two leaning clouds 1.6 percent.")
def how_far(c):
    f = ph.Frame(c, (0.8, 4.2), (0, 108))
    f.axes(r"\mathrm{distance}", r"\mathrm{energy\ left}", r"\mathrm{times\ the\ start}", r"\%", xticks=(1, 2, 3, 4),
           yticks=(25, 50, 75, 100), grid=False)
    xs = np.linspace(1, 4, 150)
    c.path([f(2, 0), f(2, 104)], color="muted", width=0.8, dash="dashed")
    for (n, colour, _), left in zip(KINDS, LEFT, strict=True):
        f.curve((xs, 100 / xs ** n), color=colour)
        f.point(2, left, color=colour)
    c.text(f(2.45, 100), "left at twice the distance:", pos="right")
    for k, ((_, colour, words), left) in enumerate(zip(KINDS, LEFT, strict=True)):
        c.text(f(2.45, 90 - 10 * k), rf"{words}: {left:.3g} \%", pos="right", color=colour)
