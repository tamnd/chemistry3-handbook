"""S15, Chapter 11, fig:bur-raise-your-eye. One level and three eyes. The slant is that of an eye 10 cm too high or too low, 30 cm away from a
tube 1.1 cm wide. The tube is drawn three times as large as it is."""

import math

from _s15 import GREY, MARK, page
from _s15_11 import eye, part, words

from chb.figlib import FULL, figure

WIDE, FAR, HIGH, READING, K = 1.1, 30.0, 10.0, 12.50, 3.0          # cm, cm, cm, mL, how large
PER_CM = math.pi * (WIDE / 2) ** 2                                 # mL for one cm of the tube
SLIP = WIDE / 2 * HIGH / FAR * PER_CM
assert f"{PER_CM:.2f} {SLIP:.2f}" == "0.95 0.17"


@figure("s15-11-raise-your-eye", size=(FULL, 3.0), kind="drawing",
        alt="A part of a tube, drawn large, with a curved surface of liquid at 12.50 mL and a scale on its right side. Three eyes on the right look at the lowest point of the curve. The line of the high eye crosses the scale at 12.33, the line of the middle one at 12.50, the line of the low one at 12.67.")
def f(c):
    page(c, FULL, 3.0)
    x, w = 2.1, WIDE * K
    high = 6.3
    ml = high / K * PER_CM
    at = part(c, x, 0.65, 0.65 + high, w, READING - ml / 2, READING + ml / 2, READING, deep=0.42, side=1)
    y, front = at(READING), x + w / 2
    for s, name, value in ((1, "too high", READING - SLIP), (0, "at the level", READING), (-1, "too low", READING + SLIP)):
        slope = s * HIGH / FAR
        x1 = 10.3
        y1 = y + slope * (x1 - x)
        good = s == 0
        c.path([(x, y), (x1 - 0.1, y1)], color=MARK if good else GREY, width=1.5 if good else 1.1, dash="solid" if good else "dashed")
        c.circle((front, y + slope * w / 2), 0.07, n=20, color=MARK if good else "ink", width=0.8, fill=MARK if good else "white")
        assert abs(at(value) - (y + slope * w / 2)) < 1e-6
        eye(c, x1, y1, 0.42, turn=math.degrees(math.atan(slope)))
        words(c, 12.3, y1 + 0.35, [name, f"{value:.2f} mL"], color=MARK if good else "ink")
    c.circle((x, y), 0.07, n=20, width=0.8, fill="ink")
