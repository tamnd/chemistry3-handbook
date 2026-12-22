"""F4, Chapter 6, fig:dep-distance. The distance of the end carbons of butane against the turn angle, for an ideal shape."""

import numpy as np
from _f4_06 import ends

from chb.figlib import FULL, figure


@figure("f4-06-butane-distance", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="The distance of the end carbons against the turn angle from 0 to 360 degrees. It is 2.55 angstroms at 0, 2.93 at "
            "60, 3.85 at 180, 2.93 at 300 and 2.55 at 360. The curve is flat near its top and near its lowest points.")
def butane_distance(c):
    c.view(-34, 385, 1.95, 4.35)
    for x in (60, 120, 180, 240, 300):
        c.segment((x, 2.3), (x, 4.0), color="light", width=0.5)
    c.axes(0, 360, 2.3, 4.0, xlabel=r"\text{turn angle, °}", ylabel=r"\text{distance, Å}", xticks=range(0, 361, 60),
           yticks=(2.5, 3.0, 3.5, 4.0), origin=(0, 2.3), over=0.08)
    c.path([(t, ends(t)) for t in np.linspace(0, 360, 181)], color="accent", width=1.4)
    for t, pos in ((0, (20, -0.13)), (60, (16, -0.09)), (180, (0, 0.13)), (300, (-17, -0.09)), (360, (-20, -0.13))):
        c.point((t, ends(t)), color="accent", r=1.8)
        c.text((t + pos[0], ends(t) + pos[1]), f"{ends(t):.2f}")
