"""T1, Chapter 8, Section 6. The evaporator with both books: kilograms and megajoules at each stream."""

from _t1 import ENERGY, arrow, dotted_box, page, words
from _t1_08 import pan, two
from _t1_numbers import JUICE_CP, STEAM

from chb.figlib import FULL, figure

H = 2.9
JUICE, WATER_OFF = 1000, 769.2
SYRUP = JUICE - WATER_OFF
IN, WALL = JUICE * JUICE_CP * 80 / 1000, (JUICE * JUICE_CP * 20 + WATER_OFF * STEAM[100][2]) / 1000
FRESH = 1000 * WALL / STEAM[120][2]
TOP = 2058.1
SYR = IN + WALL - TOP
assert (f"{IN:.0f}", f"{WALL:.1f}", f"{FRESH:.1f}", f"{SYR:.1f}") == ("304", "1811.7", "822.7", "57.6")
assert abs(WATER_OFF * (STEAM[100][1] + STEAM[100][2]) / 1000 - TOP) < 0.1


@figure("t1-08-evaporator-with-energy", size=(FULL, H), kind="apparatus",
        alt="A closed pan with a jacket. Juice comes in with 1000 kilograms and 304 megajoules. Steam leaves at the top with 769.2 kilograms and 2058.1 megajoules. Syrup leaves on the right with 230.8 kilograms and 57.6 megajoules. In the jacket 822.7 kilograms of fresh steam turn into water, and 1811.7 megajoules go through the wall into the juice. A dotted line goes round the juice.")
def way(c):
    page(c, FULL, H)
    x, y, w, h = 4.9, 1.35, 3.6, 3.3
    pan(c, x, y, w, h, level=0.5)
    m = x + w / 2
    dotted_box(c, x + 0.02, y + 0.24, x + w - 0.02, y + h + 0.45, r=0.2)
    arrow(c, [(3.0, 3.6), (x + 0.18, 3.6)], "mass", width=1.5)
    two(c, 2.85, 3.6, "juice, 1000 kg", f"{IN:.0f} MJ", pos="left")
    arrow(c, [(x + w - 0.18, 2.6), (10.3, 2.6)], "mass", width=1.5)
    two(c, 10.45, 2.6, f"syrup, {SYRUP:.1f} kg", f"{SYR:.1f} MJ", pos="right")
    arrow(c, [(m, y + h + 0.55), (m, 6.6)], "gone", width=1.5)
    two(c, m + 0.4, 6.2, f"steam, {WATER_OFF} kg", f"{TOP} MJ", pos="right")
    arrow(c, [(3.0, y + 0.2), (x, y + 0.2)], "mass", width=1.5)
    words(c, 2.85, y + 0.2, [f"fresh steam, {FRESH:.1f} kg"], pos="left")
    arrow(c, [(x + w, y + 0.2), (10.3, y + 0.2)], "mass", width=1.5)
    words(c, 10.45, y + 0.2, "water, 822.7 kg", pos="right")
    for d in (-1.1, 0.0, 1.1):
        arrow(c, [(m + d, y + 0.1), (m + d, y + 1.0)], "energy")
    words(c, m, 0.75, f"through the wall: {WALL:.1f} MJ", colour=ENERGY)
