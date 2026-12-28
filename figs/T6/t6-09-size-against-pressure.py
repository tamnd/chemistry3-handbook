"""T6, Chapter 9, section 5. Small beads are good inside and bad for the flow."""

# names
from _t6 import LINE, TANK, TUBE, page, says, tint, words
from _t6_09 import CLAY

from chb.figlib import FULL, figure
# end

H = 2.8


@figure("t6-09-size-against-pressure", size=(FULL, H), kind="drawing",
        alt="Two tubes with beads. On the left large beads with wide gaps: the fluid passes with a small push, and only the outer part of each bead works. On the right small beads with narrow gaps: nearly the whole of each bead works, and the fluid needs a strong push.")
def way(c):
    page(c, FULL, H)
    for x0, r, n, m, push, a, b in ((1.2, 0.5, 5, 3, 1.4, "a small push is enough", "only the skin of each bead works"), (7.8, 0.125, 20, 12, 4.4, "it needs a strong push", "most of each bead works")):
        y0, w, h = 3.05, 5 * 1.0, 3 * 1.0
        for i in range(n):
            for j in range(m):
                x, y = x0 + r * (2 * i + 1), y0 + r * (2 * j + 1)
                c.circle((x, y), 0.97 * r, fill=TUBE if r > 0.3 else tint(TUBE, 0.3), color=None, width=0)
                if r > 0.3:
                    c.circle((x, y), 0.86 * r, fill=tint(CLAY, 0.75), color=None, width=0)
        for y in (y0 - 0.06, y0 + h + 0.06):
            c.segment((x0 - 0.3, y), (x0 + w + 0.3, y), color=LINE, width=2.0)
        c.arrow((x0 - 1.0, y0 + h / 2), (x0 - 0.12, y0 + h / 2), color=TANK, width=push)
        words(c, x0 + w / 2, 2.4, a)
        words(c, x0 + w / 2, 1.85, b)
        words(c, x0 + w / 2, 6.55, "large beads" if r > 0.3 else "small beads")
    says(c, 13.35, 0.6, "drawn: orange is where the work is done")
