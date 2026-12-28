"""T6, Chapter 11, paper lab. Three of the twelve cards, and the slip of a task."""

# names
import math

from _t6 import page, panel, rect, says, tint, words
from _t6_09 import CLAY
from _t6_11 import FIRE, GAS, grain

from chb.figlib import FULL, figure
# end

H = 2.75


@figure("t6-11-lab-three-beds", size=(FULL, H), kind="drawing",
        alt="Three cards. Ball of 2 millimetres: 14.6 metres and 64 kilopascals. Ring of 2 millimetres: 11.9 metres and 28 kilopascals. Wheel of 2 millimetres: 9.0 metres and 26 kilopascals. Beside them a slip: the tower has a height of at most 12 metres, the fan gives at most 30 kilopascals.")
def way(c):
    page(c, FULL, H)
    for i, (name, metres, kpa) in enumerate((("ball", "14.6", "64"), ("ring", "11.9", "28"), ("wheel", "9.0", "26"))):
        x, y = 0.4 + 3.1 * i, 1.35
        panel(c, x, y, x + 2.8, y + 5.0, colour=CLAY)
        cx, cy, r = x + 1.4, y + 3.95, 0.6
        if name == "ball":
            grain(c, cx, cy, r)
        else:
            c.circle((cx, cy), r, fill=tint(CLAY, 0.45), color=CLAY, width=1.4)
            c.circle((cx, cy), 0.5 * r if name == "ring" else 0.76 * r, fill="#ffffff", color=CLAY, width=1.2)
            if name == "wheel":
                for k in range(3):
                    a = math.pi * k / 3 + math.pi / 6
                    c.segment((cx - 0.8 * r * math.cos(a), cy - 0.8 * r * math.sin(a)), (cx + 0.8 * r * math.cos(a), cy + 0.8 * r * math.sin(a)), color=tint(CLAY, 0.2), width=2.6)
        words(c, cx, y + 2.85, f"{name}, 2 mm")
        words(c, cx, y + 1.95, f"{metres} m high", colour=CLAY)
        words(c, cx, y + 1.35, f"{kpa} kPa lost", colour=GAS)
        words(c, cx, y + 0.5, "price: ?")
    x = 9.95
    rect(c, x, 1.75, x + 3.4, 6.0, colour=FIRE, width=1.4, fill=tint(FIRE, 0.92))
    words(c, x + 1.7, 5.45, "Task 2", colour=FIRE)
    words(c, x + 1.7, 3.8, ["The tower: at", "most 12 m.", "The fan: at", "most 30 kPa."])
    words(c, x + 1.7, 2.35, "Which cards?")
    says(c, 13.35, 0.4, "computed, for the model grain")
