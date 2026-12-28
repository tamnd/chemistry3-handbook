"""M3, Chapter 12, section 3. The modulus of one sheet of carbon threads against the angle of the pull."""

# names
import math

from _m3 import COMPOSITE, LINE, PULL, arrow, curve, dot, page, plot, rect, says, words
from _m3_12 import CARBON, RESIN, one_sheet, program

from chb.figlib import FILL, FULL, figure, tint
# end

H = 3.3


@figure("m3-12-turn-the-fibre", size=(FULL, H), aspect="auto", kind="graph",
        alt="The modulus in gigapascals against the angle between the pull and the threads, from 0 to 90 degrees. The line starts at 210, has 105 at 9 degrees, 12 at 45 degrees and 7.3 at 90 degrees. Nine measured dots lie a little above the line, from 244 at 0 degrees to 7.7 at 90 degrees. Three small sheets above the graph show the threads along, slanted and across the upright pull.")
def turned(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.5, 12.6, 7.0), (0, 90), (0, 250), (0, 15, 30, 45, 60, 75, 90), (0, 50, 100, 150, 200, 250), "angle between the pull and the threads, in degrees", "modulus in GPa", grid=True)
    curve(c, at, one_sheet, 0, 90, colour=COMPOSITE, width=2.2, n=360)
    for angle, stress, strain in program("turned-fibre").bars():
        dot(c, *at(angle, stress / strain / 10), colour=CARBON, r=0.1)
    h = 9.338274803809
    c.path([at(0, 105), at(h, 105), at(h, 0)], color=PULL, width=1.2, dash="dashed")
    words(c, at(h, 105)[0] + 0.15, at(h, 105)[1], r"half is left at 9 degrees", pos="right", colour=PULL)
    for x, a in ((6.3, 15), (8.9, 45), (11.5, 90)):
        y, w, t = 5.6, 0.62, math.radians(90 - a)
        rect(c, x - w, y - w, x + w, y + w, colour=LINE, width=1.0, fill=tint(RESIN, 0.55), layer=FILL)
        for k in range(-6, 7):
            u, v = x - 0.17 * k * math.sin(t), y + 0.17 * k * math.cos(t)
            s = [q for q in ((u + d * math.cos(t) / 50, v + d * math.sin(t) / 50) for d in range(-60, 61)) if abs(q[0] - x) < w - 0.03 and abs(q[1] - y) < w - 0.03]
            if len(s) > 3:
                c.segment(s[0], s[-1], color=CARBON, width=2.0)
        arrow(c, x, y + w, x, y + w + 0.5)
        arrow(c, x, y - w, x, y - w - 0.5)
        words(c, x + 0.72, y, f"{a}°", pos="right")
    says(c, 13.35, 0.22, "measured at the break of nine bars; the line is a model")
