"""T6, Chapter 9, section 3. The effectiveness factor of a slab with its two straight ends."""

# names
from _t6 import RIGHT, WRONG, mark, page, says, words
from _t6_09 import loglog, modulus, slab, trace

from chb.figlib import FULL, figure
# end

H = 3.1


@figure("t6-09-effectiveness-log-log", size=(FULL, H), kind="graph",
        alt="The effectiveness factor of a slab against the modulus, both axes with powers of ten. For small values the curve lies on 1. For large values it falls along the straight line 1 over phi. The two straight lines meet at the modulus 1, where the curve has 0.76. The regions are named all awake and only the outer part.")
def way(c):
    page(c, FULL, H)
    box = (1.5, 1.6, 9.6, 6.6)
    at = loglog(c, box, (-1, 2), (-2, 0.15), r"modulus $\varphi$", r"$\eta_\mathrm{eff}$")
    c.segment(at(0.1, 1), at(1, 1), color=RIGHT, width=1.4, dash="dashed")
    c.segment(at(1, 1), at(100, 0.01), color=WRONG, width=1.4, dash="dashed")
    trace(c, at, slab, 0.1, 100, width=2.6)
    for p in (0.5, 1, 3, 10):
        mark(c, *at(p, slab(p)))
    x, y = at(1, slab(1))
    words(c, x + 0.15, y + 0.1, "0.76", pos="right")
    x, y = at(3, slab(3))
    words(c, x + 0.15, y + 0.1, "0.33", pos="right")
    x, y = at(10, slab(10))
    words(c, x + 0.15, y + 0.1, "0.10", pos="right")
    x, y = at(0.32, 0.45)
    words(c, x, y, ["small: all of", "it works"], colour=RIGHT)
    x, y = at(6, 0.028)
    words(c, x, y, ["large: only the", "outer part works,", r"$1/\varphi$"], colour=WRONG)
    words(c, 11.75, 5.6, ["Slow reaction,", "small bead,", "fast way inside:", "to the left."], colour="mutedtext")
    words(c, 11.75, 3.2, ["Fast reaction,", "large bead,", "slow way inside:", "to the right."], colour="mutedtext")
    says(c, 13.35, 0.4, "model")
