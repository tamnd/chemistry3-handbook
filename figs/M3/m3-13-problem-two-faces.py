"""M3, Chapter 13. The faces of two broken bolts for a problem."""

import math

from _m3 import GREY, LINE, MARK, page, rect, root, says, words
from _m3_13 import NEW, OLD, face

from chb.figlib import FULL, figure


@figure("m3-13-problem-two-faces", size=(FULL, 2.8), kind="drawing",
        alt="Two round faces of broken bolts. On bolt a a smooth part with curved lines begins at the lower edge and covers four "
            "fifths of the face. A narrow rough part is left at the top. On bolt b the smooth part begins at the left edge and "
            "covers about a third. The rest is rough.")
def views(c):
    page(c, FULL, 2.8)
    def share(d):
        """The share of a circle of radius 1 that lies within the distance d of a point of its rim."""
        p, q = math.acos(d / 2), math.acos(1 - d * d / 2)
        return (d * d * p + q - 0.5 * d * math.sqrt(4 - d * d)) / math.pi
    deep = root(lambda d: share(d) - 0.8, 1.0, 1.9)
    assert abs(share(deep) - 0.8) < 1e-9 and 0.28 < share(0.86) < 0.36
    r = 1.95
    face(c, 3.0, 4.2, r, start=-90, depth=deep, rings=9, seed=5)
    face(c, 8.1, 4.2, r, start=180, depth=0.86, rings=4, seed=8)
    words(c, 3.0, 1.75, r"\textbf{bolt a}")
    words(c, 8.1, 1.75, r"\textbf{bolt b}")
    rect(c, 10.75, 5.0, 11.35, 5.5, colour=LINE, fill=OLD)
    words(c, 11.45, 5.25, "smooth", pos="right")
    rect(c, 10.75, 3.6, 11.35, 4.1, colour=LINE, fill=NEW)
    for u, v in ((10.85, 3.7), (11.05, 3.9), (11.2, 3.72), (10.95, 3.98), (11.22, 3.95)):
        c.segment((u, v), (u + 0.07, v + 0.06), color=GREY, width=0.7, layer=MARK)
    words(c, 11.45, 3.85, "rough", pos="right")
    says(c, 13.2, 0.4, "drawn")
