"""P5, Chapter 6, fig:nmd-check-too-many. Five invented lines of a gas with four dances."""

from _p5 import invented, page, says
from _p5_06 import Axis

from chb.figlib import figure

LINES = (520, 790, 1015, 1066, 2210)
assert abs((1015 + 1066) / 2 - 2 * 520) < 1


@figure("p5-06-check-too-many-lines", size=(5.3, 1.8), kind="spectrum",
        alt="Five lines with rings at their tops on a scale from 2400 on the left to 400 on the right: 2210, 1066, 1015, 790 and 520.")
def five(c):
    page(c, 5.3, 1.8)
    a = Axis(c, 0.7, 12.9, 2400, 400, 1.35)
    a.draw((2000, 1500, 1000, 500), at=5.0)
    for p in LINES:
        c.segment((a(p), 1.35), (a(p), 3.4), width=1.4)
        c.text((a(p) + {1015: 0.12, 1066: -0.12}.get(p, 0), 3.55), rf"\strut {p}", pos={1015: "right", 1066: "left"}.get(p, "above"), size="small", gap=1)
    invented(c, [(a(p), 3.4) for p in LINES])
    says(c, 13.2, 0.55, "invented gas with four dances")
