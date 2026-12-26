"""P6, Chapter 9, fig:lef-line-by-line. What was measured for each line, with what, and what the line gives."""

from _p6_09 import (
    FROM_HEATS,
    FULL,
    GREY,
    HEATS,
    LINES,
    MANY,
    SMALL,
    STORE,
    page,
    rect,
    words,
)
from chb.figlib import figure

ROWS = (("the start at 0 K", "nothing", "nobody", "0"),
        ("the ice gets warm", "heat for each kelvin", "a heater, a thermometer", LINES[0]),
        ("the ice melts", "6007 J/mol", "a heater", LINES[1]),
        ("the water gets warm", "75.29 J/(K mol)", "a heater, a thermometer", LINES[2]),
        ("it becomes steam", "44.01 kJ/mol", "a heater", LINES[3]),
        ("the steam is pressed", "3.170 kPa", "a pressure gauge", LINES[4]))


@figure("p6-09-line-by-line", size=(FULL, 2.75), kind="drawing",
        alt="A table with six lines: the line, what was measured, with what, and the entropy. The start at 0 kelvin: nothing, nobody, 0; "
            "this line is marked. Ice gets warm: 37.95. Ice melts: 6007 joules a mole, 21.99. Water gets warm: 6.59. Steam: 44.01 "
            "kilojoules a mole, 147.61. Pressed: 3.170 kilopascals, minus 28.70. Sum 185.44.")
def f(c):
    page(c, FULL, 2.75)
    for x, s, pos in ((0.3, "the line", "right"), (4.4, "what was measured", "right"), (8.2, "with what", "right"), (13.0, "gives", "left")):
        words(c, x, 6.6, s, size=SMALL, color=STORE, pos=pos)
    c.segment((0.2, 6.28), (13.2, 6.28), color=STORE, width=0.8)
    rect(c, 0.15, 5.38, 13.25, 6.18, color=MANY, fill=MANY, k=0.86, width=1.0)
    for i, (a, b, d, v) in enumerate(ROWS):
        y = 5.78 - 0.8 * i
        color = MANY if i == 0 else "ink"
        words(c, 0.3, y, a, pos="right", color=color)
        words(c, 4.4, y, b, pos="right", color=color)
        words(c, 8.2, y, d, pos="right", color=color)
        words(c, 13.0, y, v if i == 0 else f"{v:.2f}".replace("-", "$-$"), pos="left", color=color)
        if i > 1:
            c.segment((0.2, y + 0.4), (13.2, y + 0.4), color=GREY, width=0.3)
    c.segment((0.2, 1.36), (13.2, 1.36), color=STORE, width=0.8)
    words(c, 0.3, 0.9, "steam at 25 °C and 1 bar, in J/(K mol)", pos="right")
    words(c, 13.0, 0.9, r"\textbf{" + f"{FROM_HEATS:.2f}" + "}", pos="left", color=HEATS)
