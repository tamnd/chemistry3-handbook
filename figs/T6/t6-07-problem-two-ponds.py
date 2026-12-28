"""T6, Chapter 7, problems. One stream through two ponds, a small one and a large one, side by side."""

from _t6 import TANK, page, says, soft, tint, words
from _t6_07 import FULL, figure, same

H = 2.6
same((100 / 5 * 5 + 700 / 5 * 5) / 10, 80, 9)


@figure("t6-07-problem-two-ponds", size=(FULL, H), kind="drawing",
        alt="A stream of 10 cubic metres in an hour comes from the left and parts into two equal arms. The upper arm runs through a small pond of 100 cubic metres, the lower one through a large pond of 700. Behind the ponds the arms meet again, and one stream leaves.")
def way(c):
    page(c, FULL, H)
    for pts in ([(0.4, 3.3), (2.6, 3.3)], soft([(2.6, 3.3), (3.4, 3.4), (4.2, 5.0), (5.6, 5.0)]), soft([(2.6, 3.3), (3.4, 3.2), (3.7, 2.0), (4.6, 2.0)]),
                soft([(7.6, 5.0), (9.3, 5.0), (10.0, 3.4), (10.9, 3.3)]), soft([(9.0, 2.0), (9.6, 2.0), (10.0, 3.2), (10.9, 3.3)]), [(10.8, 3.3), (13.0, 3.3)]):
        c.path(pts, color=tint(TANK, 0.35), width=6)
    for x, y, w, h, v in ((6.6, 5.0, 1.15, 0.65, "100 m³"), (6.8, 2.0, 2.4, 1.2, "700 m³")):
        c.path(soft([(x - w, y), (x - 0.8 * w, y + h), (x, y + 0.9 * h), (x + 0.7 * w, y + h), (x + w, y), (x + 0.8 * w, y - h), (x - 0.1 * w, y - 0.9 * h), (x - 0.8 * w, y - h)], closed=True), closed=True, color=TANK, width=2.0, fill=tint(TANK, 0.8))
        words(c, x, y, v)
    c.arrow((0.6, 4.0), (1.9, 4.0), width=1.3)
    words(c, 1.4, 4.5, "10 m³/h")
    words(c, 3.55, 5.0, "5 m³/h", pos="left")
    words(c, 3.55, 1.7, "5 m³/h", pos="left")
    c.arrow((11.6, 4.0), (12.9, 4.0), width=1.3)
    says(c, 13.3, 0.3, "invented")
