"""T6, Chapter 9, section 5. The work of one gram against the width of the beads. The moving figure hangs on this one."""

# names
from _t6 import RIGHT, mark, page, root, says, words
from _t6_09 import CLAY, bead, loglog, same, trace, work

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("t6-09-size-slide", size=(FULL, H), kind="graph",
        alt="The working share of our bead against its width, both axes with powers of ten. Below 0.05 millimetres it is nearly 1. It is 0.65 at 0.2 millimetres, 0.18 at 1 millimetre, and 0.047 at 4 millimetres. A line marks 0.06 millimetres, where 95 percent work.")
def way(c):
    page(c, FULL, H)
    at = loglog(c, (1.5, 1.65, 10.4, 6.3), (-2, 1), (-2, 0.12), "width of the bead in mm", r"$\eta_\mathrm{eff}$, or work of one gram")
    d95 = root(lambda d: work(d) - 0.95, 0.01, 1)
    same(d95 * 1000, 57, 0)
    c.segment(at(d95, 0.01), at(d95, 0.95), color=RIGHT, width=1.4, dash="dashed")
    trace(c, at, work, 0.01, 10, colour=CLAY, width=2.6)
    for d, t in ((0.2, "0.65"), (1, "0.18"), (4, "0.047")):
        x, y = at(d, work(d))
        mark(c, x, y)
        words(c, x + 0.1, y + 0.18, t, pos="right")
    x, y = at(d95, 0.03)
    words(c, x - 0.1, y, ["0.057 mm:", "95 percent", "work"], colour=RIGHT, pos="left", gap=0)
    for y, r in ((5.4, 0.95), (3.6, 0.24), (2.7, 0.05)):
        bead(c, 12.1, y, r, spots=40 if r > 0.5 else 5)
    for y, t in ((4.1, "4 mm"), (3.05, "1 mm"), (2.3, "0.2 mm")):
        words(c, 12.1, y, t, colour="mutedtext")
    says(c, 13.35, 0.4, "computed, for our bead")
