"""S13, Chapter 2, fig:foi-three-atoms. Three drawings of an atom; only one fits all the facts of the foil."""

from _s13 import ELECTRON, PROTON
from _s13_02 import cloud

from chb.figlib import BACK, FULL, figure, tint


@figure("s13-02-problem-three-atoms", size=(FULL, 1.8), panels=3, kind="drawing",
        alt="Three atoms of the same size. A: a full red ball of plus with blue dots in it. B: a red shell of plus at the edge, and "
            "blue dots within. C: a small red spot of plus in the middle and blue dots all around.")
def three_atoms(a, b, d):
    for c in (a, b, d):
        c.view(-1.3, 1.3, -1.15, 1.15)
        c.caption = ""
    a.circle((0, 0), 1, fill=tint(PROTON, 0.7), color=PROTON, width=0.6, layer=BACK)
    b.circle((0, 0), 0.97, fill="white", color=PROTON, width=4.0, layer=BACK)
    d.circle((0, 0), 1, fill=tint(ELECTRON, 0.93), color=None, layer=BACK)
    cloud(a, 0, 0, 0.93, 60, 21)
    cloud(b, 0, 0, 0.86, 60, 22)
    cloud(d, 0, 0, 0.97, 60, 23)
    d.circle((0, 0), 0.05, fill=PROTON, color="white", width=0.4)
