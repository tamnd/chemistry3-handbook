"""T1, Chapter 5, Problems. A cooling tower: the water goes round, vapour leaves, and some of the water is thrown away."""

from _t1 import GONE, MASS, ROUND, WATER, arrow, dotted_box, page, tint, words
from _t1_05 import BACK, block

from chb.figlib import FULL, figure

H = 3.2


@figure("t1-05-problem-cooling-tower", size=(FULL, H), kind="drawing",
        alt="Warm water comes from the plant to the top of a tower and runs down in it. Vapour leaves at the top, 100 kg in a minute, without salt. Cool water collects in the basin below and goes back to the plant. Fresh water with a little salt comes into the basin. A stream of the salty water is thrown away. A dotted line surrounds tower and plant, and only the vapour, the fresh water and the water thrown away cross it.")
def way(c):
    page(c, FULL, H)
    dotted_box(c, 2.6, 0.4, 10.6, 6.75)
    c.path([(3.9, 1.95), (4.45, 4.0), (4.25, 5.85), (6.55, 5.85), (6.35, 4.0), (6.9, 1.95)], closed=True, width=1.3, fill="white", layer=0)
    c.path([(3.7, 1.15), (7.1, 1.15), (7.1, 1.75), (3.7, 1.75)], closed=True, color=None, fill=tint(WATER, 0.65), layer=BACK)
    c.path([(3.7, 1.95), (3.7, 1.15), (7.1, 1.15), (7.1, 1.95)], width=1.4)
    for k in range(5):
        x = 4.75 + 0.33 * k
        c.segment((x, 4.7), (5.4 + 1.35 * (x - 5.4), 2.1), color=WATER, width=1.1, dash="dashed")
    words(c, 5.4, 3.1, "tower")
    c.rounded_rect(4.9, 2.88, 5.9, 3.32, 0.05, color=None, fill="white", layer=2)
    block(c, 9.1, 3.3, "plant", 1.7, 1.2)
    arrow(c, [(7.1, 1.45), (9.1, 1.45), (9.1, 2.7)], "round")
    words(c, 8.2, 1.75, "cool", colour=ROUND)
    arrow(c, [(9.1, 3.9), (9.1, 4.95), (4.6, 4.95)], "round")
    words(c, 8.2, 5.3, "warm", colour=ROUND)
    arrow(c, [(5.4, 5.6), (5.4, 7.35)], "gone")
    words(c, 5.7, 7.35, "vapour: 100 kg in a minute, no salt", pos="right", gap=0, colour=GONE)
    arrow(c, [(0.3, 1.6), (3.7, 1.6)])
    words(c, 1.4, 2.25, ["fresh water,", "a little salt"], colour=MASS)
    arrow(c, [(5.4, 1.15), (5.4, 0.85), (13.0, 0.85)], "gone")
    words(c, 11.95, 1.95, ["thrown away,", "five times", "as salty"], colour=GONE)
