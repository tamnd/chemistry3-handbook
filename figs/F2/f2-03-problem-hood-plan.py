"""F2, Chapter 3, fig:eha-problem-hood-plan. The plan of a room with four places for a hood."""

import math

from _f2_03 import AIR, LIQUID, STEEL

from chb.figlib import FULL, figure, tint

SPOTS = {"A": (0.75, 3.15, 1.85, 5.15), "B": (4.9, 5.55, 6.9, 6.65), "C": (6.2, 0.75, 8.2, 1.85), "D": (11.55, 4.55, 12.65, 6.55)}


@figure("f2-03-problem-hood-plan", size=(FULL, 2.95), kind="drawing",
        alt="A room from above. The door is in the left wall near the lower corner and swings into the room. A window that opens is in the upper wall, left of the middle. A bench stands in the "
            "middle. People walk from the door along the lower wall to a sink in the lower right corner. Place A is on the left wall right beside the door. Place B is under the "
            "window. Place C is on the lower wall, at the path. Place D is in the upper right corner, far from the door, the window and the path.")
def plan(c):
    c.view(0, 13.4, 0, 7.45)
    x0, x1, y0, y1 = 0.6, 12.8, 0.6, 6.8
    c.path([(x0, 1.0), (x0, y0), (x1, y0), (x1, y1), (6.7, y1)], width=2.4)
    c.path([(4.3, y1), (x0, y1), (x0, 2.6)], width=2.4)
    for d in (-0.09, 0.09):
        c.segment((4.3, y1 + d), (6.7, y1 + d), color=AIR, width=1.1)
    c.text((5.5, y1 + 0.33), "window that opens", gap=0, color=AIR)
    arc = [(x0 + 1.6 * math.cos(t), 1.0 + 1.6 * math.sin(t)) for t in [math.pi / 2 * i / 12 for i in range(13)]]
    c.path(arc, color="muted", width=0.7, dash="dashed")
    c.segment((x0, 1.0), (x0 + 1.6, 1.0), width=1.6)
    c.text((x0 + 0.15, 1.95), "door", pos="right", gap=0)
    c.rounded_rect(4.0, 3.3, 9.6, 4.6, 0.08, fill=tint(STEEL, 0.75), color=STEEL, width=0.9)
    c.text((6.8, 3.95), "bench", gap=0)
    c.rounded_rect(11.5, 0.8, 12.6, 1.9, 0.12, fill=tint(AIR, 0.8), color=AIR, width=0.9)
    c.text((12.05, 1.35), "sink", gap=0)
    c.path([(2.4, 1.5), (3.6, 2.45), (6.0, 2.5), (9.5, 2.5), (11.3, 1.6)], color=LIQUID, width=1.4, dash="dashed", arrow="<->")
    c.text((9.9, 2.9), "way of the people", gap=0, color=LIQUID)
    for letter, (a, b, d, e) in SPOTS.items():
        c.polygon([(a, b), (d, b), (d, e), (a, e)], fill="white", width=1.4)
        c.text(((a + d) / 2, (b + e) / 2), letter, gap=0)
