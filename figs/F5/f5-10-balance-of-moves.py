"""F5, Chapter 10: a thousand molecules on two levels, and as many go up as come down."""

import math

from _f5_10 import LOWER, STRUT, UPPER, page, says

from chb.figlib import FULL, figure


@figure("f5-10-balance-of-moves", size=(FULL, 2.3), kind="energy-profile",
        alt="Two levels with bars as long as the number of molecules on them: 269 on the upper one and 731 on the lower one. An arrow up and an arrow down of "
            "the same width stand between them, each with the number 269. The upper bar goes down as a whole, and of the lower one 0.368 of all go up.")
def balance(c):
    page(c, FULL, 2.3)
    b = math.exp(-1)
    up = round(1000 * b / (1 + b))
    down = 1000 - up
    assert (up, down, round(down * b)) == (269, 731, 269)
    k = 12.0 / 1000
    for y, n, color, fill in ((4.2, up, UPPER, "#FBEBD8"), (0.75, down, LOWER, "#DBEAFE")):
        c.polygon([(0.5, y), (0.5 + k * n, y), (0.5 + k * n, y + 0.75), (0.5, y + 0.75)], color=color, width=1.5, fill=fill)
        c.text((0.5 + k * n / 2, y + 0.375), STRUT + rf"\textbf{{{n}}}", color=color)
    says(c, 3.95, 4.57, "on the upper level", color=UPPER)
    says(c, 9.45, 1.12, "on the lower level", color=LOWER)
    c.segment((0.5 + k * 269, 0.75), (0.5 + k * 269, 1.5), color=LOWER, width=0.9, dash="dashed")
    c.arrow((1.2, 1.65), (1.2, 4.05), color="ink", width=2.4)
    c.arrow((2.9, 4.05), (2.9, 1.65), color="ink", width=2.4)
    says(c, 1.4, 2.85, "269 up")
    says(c, 3.1, 2.85, "269 down")
    c.label((5.4, 3.3), r"731 \times \mathrm{e}^{-1} = 269", pos="right", gap=0)
    says(c, 5.4, 2.55, "of those that try to climb, 0.368 may go")
