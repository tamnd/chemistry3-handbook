"""S2, Front matter, fig:s2-waiting. An hour, a night and five days."""

from _s2 import box, clock, star, strip, tray
from _s2_00 import CM, INK, Art
from _s2_03 import window
from _s2_04 import cup
from _s2_10 import lying, rack
from _s2_fridge import freezer_cut

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-00-waiting", size=(FULL, 2.6), kind="drawing",
        alt="Three pictures. One: a star of water on a dark tray, and a clock with one coloured hour. Two: an open plastic cup with ice in a "
            "freezer, and a window with the night. Three: slices of apple on a rack, and five small boxes with a tick in each.")
def waiting(c):
    h = CM * 2.6
    bs = strip(c, 3, FULL, 2.6, top=None)
    mid = [(b[0] + b[2]) / 2 for b in bs]
    t = Art(c, (mid[0], 1.55), 0.92)
    tray(t)
    star(t.sub((0, 0.05), 0.85))
    clock(Art(c, (mid[0] + 0.1, 4.45), 1.25), 4, 0, 60)
    z = Art(c, (mid[1], 0.45), 0.9)
    freezer_cut(z)
    cup(z.sub((-0.2, 0.42), 0.95), 1.3, True)
    window(Art(c, (mid[1] + 0.25, 4.95), 1.05), "night")
    r = Art(c, (mid[2], 1.6), 0.92)
    rack(r)
    for x in (-1.05, 0, 1.05):
        lying(r.sub((x, -0.1), 0.5), 0.6)
    a = Art(c)
    for k in range(5):
        x, y = mid[2] - 1.72 + 0.72 * k, h - 2.3
        a.shape(box(x, y, x + 0.56, y + 0.56, 0.06), "#FFFFFF", INK, 1.3)
        a.stroke([(x + 0.12, y + 0.28), (x + 0.24, y + 0.13), (x + 0.46, y + 0.45)], "#2E7D43", 3.0, soft=False)
