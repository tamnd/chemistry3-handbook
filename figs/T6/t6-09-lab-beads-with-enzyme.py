"""T6, Chapter 9, the data lab. The value of the study on the curve of a sphere, and the size that would work with 95 percent."""

# names
from _t6 import RIGHT, TUBE, dot, mark, page, root, says, words
from _t6_09 import ball, bead, loglog, modulus, same, trace

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("t6-09-lab-beads-with-enzyme", size=(FULL, H), kind="graph",
        alt="The working share of a sphere against the modulus, both axes with powers of ten. A dot at the modulus 1.215 with 0.598 stands on the curve: beads of 3.2 millimetres in the study. A small square at the modulus 0.30 with 0.95: beads of 0.8 millimetres.")
def way(c):
    page(c, FULL, H)
    at = loglog(c, (1.5, 1.65, 9.4, 6.2), (-1, 1), (-1, 0.12), r"modulus $\varphi$ of a sphere", r"$\eta_\mathrm{eff}$")
    trace(c, at, ball, 0.1, 10, width=2.4)
    x, y = at(1.215, 0.598)
    dot(c, x, y, colour=TUBE, r=0.12)
    words(c, x + 0.2, y + 0.3, ["from the study:", "1.215 and 0.598"], pos="right", colour=TUBE)
    p = root(lambda q: ball(q) - 0.95, 0.01, 1)
    same(p, 0.2995, 4)
    x, y = at(p, 0.95)
    mark(c, x, y, colour=RIGHT, r=0.1)
    words(c, x, y - 0.6, ["95 percent:", "0.30"], colour=RIGHT)
    for y, r, t in ((4.75, 1.0, "3.2 mm"), (2.9, 0.25, "0.8 mm")):
        bead(c, 11.8, y, r, colour="#7BA05B", spots=0)
        words(c, 11.8, y - r - 0.32, t, colour="mutedtext")
    says(c, 13.35, 0.4, "computed by the study and by us")
