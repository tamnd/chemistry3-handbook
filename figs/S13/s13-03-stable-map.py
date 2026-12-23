"""S13, Chapter 3, fig:zed-stable-map. N against Z for the atoms that nature has, Z from 1 to 20."""

from _s13 import PROTON
from _s13_03 import SLOW, STABLE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("s13-03-stable-map", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt=("A map with the proton number Z from 0 to 20 to the right and the number of neutrons N from 0 to 28 upward. 45 full "
             "dots lie in a narrow band. 13 of them are on the line N equals Z, the last one at 20. Two dots are below the line. Two "
             "rings, at Z 19 with N 21 and at Z 20 with N 28, decay slowly."))
def stable(c):
    ph.plot_frame(c, 0, 20.6, 0, 29, "Z", "N", xticks=range(0, 21, 2), yticks=range(0, 29, 4))
    c.segment((0, 0), (20.6, 20.6), color="muted", width=0.9, dash="dashed")
    c.text((16.9, 14.6), "N = Z", pos="center", color="mutedtext")
    for z, n in STABLE:
        c.point((z, n), color=PROTON, r=2.0)
    for z, a in sorted(SLOW):
        c.label((z, a - z), r"\scalebox{1.7}{$\circ$}", pos="center", color=PROTON, math=False)
