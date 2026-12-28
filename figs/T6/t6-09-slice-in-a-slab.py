"""T6, Chapter 9, section 3. A thin slice in a slab: what comes in, what goes out and what is used up."""

# names
from _t6 import A, B, page, says, words
from _t6_09 import CLAY, level, shades

from chb.figlib import FULL, figure
# end

H = 2.95


@figure("t6-09-slice-in-a-slab", size=(FULL, H), kind="drawing",
        alt="Half of a porous slab from the side. The middle of the slab is a dashed line at the left, and the open side is at the right, with the fluid behind it. The tint gets paler towards the middle. A thin slice at the place x has the thickness delta x. An arrow comes in from the right, a smaller one goes out to the left, and a third one points down in the slice: used up.")
def way(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 1.9, 9.6, 2.55, 6.1
    shades(c, x0, y0, x1, y1, lambda s: level(2, s))
    shades(c, x1, y0, x1 + 1.6, y1, lambda s: 1.0, n=2)
    c.segment((x0, y0), (x1, y0), color=CLAY, width=1.6)
    c.segment((x0, y1), (x1, y1), color=CLAY, width=1.6)
    c.segment((x1, y0), (x1, y1), color=CLAY, width=1.6)
    c.segment((x0, y0 - 0.25), (x0, y1 + 0.3), width=1.2, dash="dashed")
    a, b = 5.4, 6.15
    for x in (a, b):
        c.segment((x, y0), (x, y1), width=1.6)
    c.arrow((7.75, 4.9), (b + 0.08, 4.9), color=A, width=3.4)
    c.arrow((a - 0.08, 4.9), (4.3, 4.9), color=A, width=2.0)
    c.arrow(((a + b) / 2, 4.2), ((a + b) / 2, 2.95), color=B, width=2.6)
    words(c, 7.4, 5.35, "comes in")
    words(c, 4.55, 5.35, "goes out")
    words(c, 6.35, 3.3, "used up", pos="right", gap=0)
    words(c, x1 + 0.8, 5.35, "fluid")
    words(c, x1 + 0.8, 4.3, r"$c_\mathrm{s}$")
    words(c, a - 0.08, y0 - 0.3, "$x$")
    words(c, b + 0.35, y0 - 0.3, r"$x + \Delta x$")
    c.arrow((x0, 1.55), (x1, 1.55), width=1.0)
    words(c, x0, 1.2, "0, the middle", pos="center")
    words(c, x1, 1.2, "$L$")
    says(c, 13.35, 0.45, "drawn: half of the slab, the darker the more A")
