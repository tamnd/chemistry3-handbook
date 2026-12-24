"""T1, Chapter 8, a problem. The cold water of the shower passes the drain before it comes to the heater. Two numbers are missing."""

from _t1 import ENERGY, arrow, page, tint, words
from _t1_08 import COLD, HOT, METAL, rect

from chb.figlib import FULL, figure

H = 2.7
FLOW = 8 / 60 * 4.18
GAIN = FLOW * 15                                              # kW, checked with the solution
assert f"{GAIN:.2f}" == "8.36" and f"{FLOW * 11:.1f}" == "6.1"


@figure("t1-08-problem-heat-from-the-drain", size=(FULL, H), kind="apparatus",
        alt="Cold water of 12 degrees Celsius goes along one side of a wall and then to a heater, with a question mark for its temperature. From the heater it goes to the shower with 38 degrees. The water of the drain comes with 35 degrees, goes along the other side of the wall in the opposite direction, and leaves with 20 degrees. The power of the heater has a question mark.")
def way(c):
    page(c, FULL, H)
    x0, x1, wall = 2.6, 6.4, 1.95
    rect(c, x0, wall + 0.1, x1, wall + 0.8, width=1.1, fill=tint(COLD, 0.78))
    rect(c, x0, wall - 0.8, x1, wall - 0.1, width=1.1, fill=tint(HOT, 0.78))
    rect(c, x0, wall - 0.1, x1, wall + 0.1, width=0.9, fill=tint(METAL, 0.1))
    for d in (-1.1, 0.0, 1.1):
        arrow(c, [((x0 + x1) / 2 + d, wall - 0.6), ((x0 + x1) / 2 + d, wall + 0.6)], "energy")
    up, low = wall + 0.45, wall - 0.45
    arrow(c, [(1.5, up), (x0, up)], colour=COLD, width=1.6)
    arrow(c, [(x1, up), (7.4, up), (7.4, 4.6), (8.0, 4.6)], colour=COLD, width=1.6)
    rect(c, 8.0, 4.1, 9.7, 5.1, width=1.1, fill="white")
    words(c, 8.85, 4.6, "heater")
    arrow(c, [(8.85, 6.3), (8.85, 5.1)], "energy")
    words(c, 9.1, 5.85, "? kW", pos="right", colour=ENERGY)
    c.path([(9.7, 4.6), (11.3, 4.6), (11.3, 4.25)], color=HOT, width=1.6)
    c.path([(10.95, 4.0), (11.65, 4.0), (11.45, 4.25), (11.15, 4.25)], closed=True, width=1.0, fill=tint(METAL, 0.3))
    for k in range(5):
        x = 11.05 + 0.125 * k
        c.segment((x, 3.92), (x + 0.12 * (k - 2), 2.1), color=HOT, width=0.8, dash="dashed")
    c.path([(10.2, 2.05), (10.4, 1.75), (12.2, 1.75), (12.4, 2.05)], width=1.2)
    arrow(c, [(11.3, 1.75), (11.3, low), (x1, low)], colour=HOT, width=1.6)
    arrow(c, [(x0, low), (1.5, low)], colour=HOT, width=1.6)
    words(c, 1.4, up, "12 °C", pos="left", colour=COLD)
    words(c, 1.4, low, "20 °C", pos="left", colour=HOT)
    words(c, 7.25, 3.5, "? °C", pos="left", colour=COLD)
    words(c, 10.55, 5.0, "38 °C", colour=HOT)
    words(c, 9.0, low - 0.4, "35 °C", colour=HOT)
    words(c, 11.9, low - 0.4, "drain")
    words(c, 12.45, 4.1, "shower")
    words(c, 3.4, 5.2, "8 kg in each minute", colour="mutedtext")
    words(c, (x0 + x1) / 2, 0.55, "one wall, two streams", colour="mutedtext")
