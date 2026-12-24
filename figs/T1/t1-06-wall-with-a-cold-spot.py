"""T1, Chapter 6, Section 5. A corner of a room in winter, and the relative humidity of the air at each wall."""

from _t1 import page
from _t1_06 import GREY, WATER, dew, p_star, rect, tint, words

from chb.figlib import FULL, figure

H = 3.2
THERE = 0.60 * p_star(20)
AT = {t: round(100 * THERE / p_star(t)) for t in (13, 16, 19)}
assert AT == {13: 94, 16: 77, 19: 64} and round(dew(THERE), 1) == 12.0


@figure("t1-06-wall-with-a-cold-spot", size=(FULL, H), kind="drawing",
        alt="A room seen from above. The air in it has 20 degrees Celsius and 60 percent. The inner wall has 19 degrees, and the air at it 64 percent. The outer wall has 16 degrees, and the air at it 77 percent. The corner behind a cupboard has 13 degrees, and the air at it 94 percent. The dew point is 12 degrees.")
def way(c):
    page(c, FULL, H)
    wall = tint(GREY, 0.55)
    c.path([(3.0, 1.0), (3.0, 7.1), (12.6, 7.1), (12.6, 6.4), (3.7, 6.4), (3.7, 1.0)], closed=True, width=1.2, fill=wall)
    rect(c, 9.6, 1.0, 9.85, 6.4, width=1.0, fill=tint(GREY, 0.8))
    rect(c, 4.05, 4.1, 5.75, 6.05, width=1.1, fill=tint("#8A6D3B", 0.5))
    words(c, 4.9, 5.05, "cupboard")
    c.path([(3.72, 6.38), (3.72, 5.2), (3.95, 5.35), (4.0, 6.1), (5.6, 6.15), (5.65, 6.38)], closed=True, color=None, fill=tint(WATER, 0.35))
    words(c, 7.3, 3.7, ["the air of the room", "20 °C, 60 \\%"])
    words(c, 7.3, 2.6, "dew point 12.0 °C", colour="mutedtext")
    words(c, 1.4, 7.0, "outside", colour="mutedtext")
    words(c, 1.4, 6.55, "0 °C", colour="mutedtext")
    for (x, y), (u, v), t, name, side in (((3.7, 6.35), (2.3, 5.4), 13, "corner", "left"), ((3.75, 2.2), (2.3, 2.2), 16, "outer wall", "left"),
                                         ((9.6, 3.2), (10.6, 3.2), 19, "inner wall", "right")):
        c.segment((x, y), (u, v), color=GREY, width=0.7)
        words(c, u, v + 0.24, f"{name}, {t} °C", pos=side, gap=1.5)
        words(c, u, v - 0.24, f"{AT[t]} \\%", pos=side, gap=1.5, colour=WATER, size="large")
