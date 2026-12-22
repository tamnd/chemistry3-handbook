"""S13, Chapter 7, fig:roo-p-has-two-halves. One p cloud of hydrogen, whole and cut open, with the plane where it is never found."""

from _s13 import PROTON, page
from _s13_07 import cut, field, looks, ruler, speckle, spot, turned

from chb.figlib import FULL, figure

HALF = 0.52
DOTS, SLICE = looks(1500, 8, 2, 1, 0), cut(2, 1, 0, 1300, HALF, seed=4)


@figure("s13-07-p-has-two-halves", size=(FULL, 2.55), kind="orbital", aspect="equal",
        alt="One p cloud in two pictures. Left: the whole cloud in space with three axes, one half above and one half below the nucleus. "
            "Right: a cut through it. A dashed red line lies between the two halves, and no dot lies on it.")
def halves(c):
    page(c, FULL, 2.55)
    s, w = 5.0, 5.8
    field(c, 0.1, 0.62, w, w)
    turned(c, (3.0, 3.52), DOTS[abs(DOTS).max(axis=1) < 0.5], s, axes=2.45, size=1.0)
    spot(c, 3.0, 3.52)
    field(c, 7.5, 0.62, w, w)
    speckle(c, ((10.4 + s * a, 3.52 + s * b) for a, b in SLICE), size=1.1)
    spot(c, 10.4, 3.52)
    c.segment((7.6, 3.52), (13.2, 3.52), color=PROTON, width=1.3, dash="dashed", layer=3)
    c.text((7.6, 3.52), "never", pos="above right", gap=3, size="footnotesize", color=PROTON)
    c.text((7.6, 3.52), "found here", pos="below right", gap=3, size="footnotesize", color=PROTON)
    ruler(c, 12.5, 1.15, s, 0.2)
    c.text((3.0, 0.25), "the whole cloud", pos="center")
    c.text((10.4, 0.25), "cut open", pos="center")
