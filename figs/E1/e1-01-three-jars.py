"""E1, Chapter 1, fig:soa-three-jars. The same soap in rain water, in hard tap water, and in hard tap water with washing soda."""

from _e1 import page
from _e1_01 import SCUM, STRUT, WATER, foam, jar, tint

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("e1-01-three-jars", size=(FULL, 2.35), kind="drawing",
        alt="Three closed jars, each half full. The first, with rain water, has a thick foam on clear water. The second, with hard tap water, has no foam, "
            "its water is cloudy, and grey flakes float in it. The third, with the same tap water and washing soda, has a thick foam again.")
def three_jars(c):
    page(c, FULL, 2.35)
    for k, (one, two) in enumerate((("rain water", "foam"), ("hard tap water", "grey flakes, no foam"), ("the same tap water", "with washing soda: foam"))):
        x = 2.2 + 4.55 * k
        w = 2.5
        y = jar(c, x - w / 2, 1.35, w, 3.7, 1.65, fill=tint(WATER, 0.78) if k != 1 else "#D5DCDD")
        if k != 1:
            foam(c, x - w / 2 + 0.04, x + w / 2 - 0.04, y - 0.05, y + 1.25, 0.19, 1 + k)
        else:
            for j in range(26):
                u, v = (j * 0.754878 + 0.13) % 1, (j * 0.569840 + 0.2) % 1
                q = (x - 1.08 + 2.16 * u, 1.5 + 1.45 * v ** 0.6)
                s = 0.06 + 0.05 * ((j * 0.38) % 1)
                c.path([(q[0] - s, q[1]), (q[0] - 0.2 * s, q[1] + 0.8 * s), (q[0] + 1.2 * s, q[1] + 0.3 * s), (q[0] + 0.5 * s, q[1] - 0.7 * s)], closed=True,
                       color="#6B675E", width=0.4, fill=SCUM)
        c.text((x, 0.85), STRUT + one)
        c.text((x, 0.4), STRUT + two, color="mutedtext")
