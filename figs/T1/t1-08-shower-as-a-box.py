"""T1, Chapter 8, Section 2. The shower as a box, and the kettles with the same power."""

from _t1 import ENERGY, WATER, arrow, page, words
from _t1_08 import GREY, HOT, kettle, two
from _t1_flowsheet import Sheet

from chb.figlib import FULL, figure

H = 2.35
POWER = 8 * 4.18 * 26 / 60
IN, OUT = 8 * 4.18 * 12 / 60, 8 * 4.18 * 38 / 60
KETTLE = 2.2
assert f"{POWER:.1f}" == "14.5" and abs(IN + POWER - OUT) < 1e-9 and 6 < POWER / KETTLE < 7


@figure("t1-08-shower-as-a-box", size=(FULL, H), kind="drawing",
        alt="A heater as a box with a line round it. Water comes in with 12 degrees Celsius and leaves with 38 degrees, 8 kilograms in one minute. A red wavy arrow brings 14.5 kilowatts. The water runs through a shower head and into the drain. On the right stand six kettles and a part of a seventh: 14.5 kilowatts are 6.6 kettles of 2.2 kilowatts.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    y = 3.7
    s.unit("h", 3.9, y, "heater", w=1.7, h=1.0)
    s.go(None, (1.75, y), "h", colour=WATER)
    s.around("h", pad=0.35)
    arrow(c, [(3.9, 1.75), (3.9, y - 0.5)], "energy")
    words(c, 3.9, 1.45, f"{POWER:.1f} kW", colour=ENERGY)
    two(c, 1.65, y, "12 °C", f"{IN:.1f} kW", pos="left")
    words(c, 3.9, 5.3, "8 kg in each minute", colour="mutedtext")
    c.path([(4.75, y), (6.2, y), (6.2, y + 1.0), (7.3, y + 1.0), (7.3, y + 0.75)], color=HOT, width=1.4)
    c.path([(6.95, y + 0.5), (7.65, y + 0.5), (7.45, y + 0.75), (7.15, y + 0.75)], closed=True, width=1.0, fill="#C9CDD3")
    for k in range(5):
        x = 7.05 + 0.125 * k
        c.segment((x, y + 0.42), (x + 0.16 * (k - 2), 1.45), color=HOT, width=0.8, dash="dashed")
    c.path([(6.3, 1.4), (6.45, 1.15), (7.15, 1.15), (7.15, 0.75)], width=1.1)
    c.path([(8.3, 1.4), (8.15, 1.15), (7.45, 1.15), (7.45, 0.75)], width=1.1)
    c.arrow((7.3, 1.1), (7.3, 0.25), color=HOT, width=1.4)
    words(c, 7.6, 0.5, "drain", pos="right")
    two(c, 8.0, 3.0, "38 °C", f"{OUT:.1f} kW", pos="right")
    share = POWER / KETTLE
    for k in range(7):
        x, z = 9.75 + 1.2 * (k % 3), 4.1 - 1.35 * (k // 3)
        if k < 6:
            kettle(c, x, z, 0.55)
        else:
            kettle(c, 9.75 + 1.2, z, 0.55, inside=True, level=share - 6)
    words(c, 11.35, 5.55, "the same power:")
    words(c, 11.35, 0.75, f"{share:.1f} kettles of {KETTLE} kW")
    assert GREY
