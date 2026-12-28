"""M3, Chapter 12, section 3. Four sheets of threads and the modulus of the stack in all directions of its plane."""

# names
import math

from _m3 import COMPOSITE, LINE, PULL, page, says, words
from _m3_12 import CARBON, RESIN, stack

from chb.figlib import BACK, FULL, MAIN, figure, tint
# end

H = 3.6
KINDS = ((0, CARBON), (90, PULL), (45, COMPOSITE))


@figure("m3-12-plies-that-cross", size=(FULL, H), aspect="auto", kind="drawing",
        alt="On the left four sheets one above the other, seen from the side, with threads at 0, 45, 90 and 135 degrees. On the right three closed curves around one point: the modulus of a stack for each direction. All sheets alike: a slim tongue to 210 gigapascals on both sides, and 7 across. Every second sheet crosswise: a star with four arms of 109 and hollows of 19 between them. Each sheet turned by 45 degrees: a circle of 77.")
def stacks(c):
    page(c, FULL, H)
    for k in range(4):
        x0, y0 = 0.5, 6.6 - 1.55 * k
        p = lambda u, v, x0=x0, y0=y0: (x0 + 2.9 * u + 1.35 * v, y0 + 1.25 * v)
        c.path([p(0, 0), p(1, 0), p(1, 1), p(0, 1)], closed=True, color=LINE, width=1.0, fill=tint(RESIN, 0.55), layer=BACK)
        t = math.radians(45 * k)
        for j in range(-9, 10):
            u, v = 0.5 - 0.095 * j * math.sin(t), 0.5 + 0.095 * j * math.cos(t)
            s = [q for q in ((u + d * math.cos(t) / 60, v + d * math.sin(t) / 60) for d in range(-60, 61)) if 0.03 < q[0] < 0.97 and 0.04 < q[1] < 0.96]
            if len(s) > 4:
                c.segment(p(*s[0]), p(*s[-1]), color=CARBON, width=1.6)
        words(c, 4.85, y0 + 0.45, f"{45 * k}°", pos="right")
    x, y, r = 9.75, 5.0, 3.35 / 210
    for v in (100, 200):
        c.circle((x, y), v * r, color="light", width=0.8, layer=BACK)
    c.segment((x - 3.6, y), (x + 3.6, y), color="light", width=0.8, layer=BACK)
    c.segment((x, y - 3.45), (x, y + 3.45), color="light", width=0.8, layer=BACK)
    words(c, x + 0.1, y + 100 * r + 0.2, "100", pos="right", colour="mutedtext")
    words(c, x + 0.1, y + 200 * r - 0.35, r"200\,GPa", pos="right", colour="mutedtext")
    for turn, colour in KINDS:
        sheets = [turn * k for k in range(4)]
        pts = [(x + stack(sheets, a) * r * math.cos(math.radians(a)), y + stack(sheets, a) * r * math.sin(math.radians(a))) for a in range(0, 360)]
        c.path(pts, closed=True, color=colour, width=2.0, layer=MAIN)
    words(c, 11.9, 5.45, "all alike", colour=CARBON)
    words(c, 11.75, 7.0, ["each turned", "by 45°"], colour=COMPOSITE)
    words(c, 8.0, 2.6, ["every second", "crosswise"], colour=PULL)
    says(c, 13.35, 0.22, "computed with the model for one sheet of carbon threads")
