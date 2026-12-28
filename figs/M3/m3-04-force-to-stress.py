"""M3, Chapter 4, section 1. One load on two wires. The moving figure hangs on this one."""

# names
import math

from _m3 import LINE, METAL, PULL, page, rect, says, words
from _m3_04 import kind

from chb.figlib import FULL, MARK, figure, tint
# end

H = 2.75


@figure("m3-04-force-to-stress", size=(FULL, H), kind="drawing",
        alt="Two steel wires hang from a beam, each with a load of 10 kilograms. The left one is 1 millimetre wide, its cross section has 0.79 square millimetres, and each of them bears 125 newtons. The right one is 2 millimetres wide, its cross section has 3.14 square millimetres, and each of them bears 31 newtons.")
def share(c):
    page(c, FULL, H)
    for x, w, area, stress in ((3.3, 1.0, "0.79", "125"), (10.1, 2.0, "3.14", "31")):
        rect(c, x - 1.5, 6.2, x + 0.3, 6.45, colour=LINE, fill=tint(LINE, 0.5))
        rect(c, x - 0.6 - 0.07 * w, 2.7, x - 0.6 + 0.07 * w, 6.2, colour=METAL, width=0.9, fill=tint(METAL, 0.4))
        c.polygon([(x - 1.15, 1.85), (x - 0.05, 1.85), (x - 0.25, 2.7), (x - 0.95, 2.7)], fill=tint(PULL, 0.75), color=PULL, width=1.1)
        words(c, x - 0.6, 2.24, "10 kg")
        r = 0.55 * w
        cx, cy = x + 1.75, 4.55
        c.circle((cx, cy), r, fill=tint(METAL, 0.6), color=METAL, width=1.2)
        n = 5
        for i in range(-3, 4):
            for j in range(-3, 4):
                p = (0.42 * i, 0.42 * j)
                if math.hypot(*p) < r - 0.1:
                    c.circle((cx + p[0], cy + p[1]), 0.045 if w > 1 else 0.09, fill=PULL, color=PULL, width=0.4, layer=MARK)
        words(c, cx, cy - r - 0.35, f"{w:.0f} mm wide")
        words(c, cx, 2.6, rf"{area} mm$^2$")
        words(c, x + 0.5, 1.3, rf"{stress} N on each mm$^2$, or {stress} MPa")
    words(c, 6.1, 6.32, "cross section, seen from the end", colour="mutedtext")
    says(c, 13.35, 0.4, "computed, with 9.81 N for each kilogram")
