"""B2, Chapter 11, fig:mtc-teeth. Rings with 8, 10 and 14 teeth, cut open, over three thirds."""

from _b2_11 import PHOSPHATE, TURN, atp, ends, page, rect, say, tint
from chb.figlib import FULL, figure

H = 3.2


@figure("b2-11-teeth-against-thirds", size=(FULL, H), kind="drawing",
        alt="Three strips lie under a line that is divided into three thirds. At the end of each third stands an ATP. The strip with 8 teeth has 3, "
            "3 and 2 teeth for the three ATP, the one with 10 teeth has 4, 3 and 3, and the one with 14 teeth has 5, 5 and 4. The fields of each "
            "group have their own shade.")
def draw(c):
    page(c, FULL, H)
    x0, long = 2.3, 9.0
    for k in range(1, 4):
        x = x0 + long * k / 3
        c.segment((x, 0.85), (x, 6.7), color=PHOSPHATE, width=1.2, dash="dashed")
        atp(c, x, 7.05, 0.3, "")
        say(c, x - long / 6, 7.05, ("first third", "second third", "last third")[k - 1], color="mutedtext")
    shades = (0.25, 0.6, 0.82)
    for y, n in ((5.3, 8), (3.35, 10), (1.4, 14)):
        stops = [0, *ends(n)]
        for j in range(n):
            g = next(i for i in range(3) if j < stops[i + 1])
            rect(c, x0 + long * j / n, y, x0 + long * (j + 1) / n, y + 0.8, tint(TURN, shades[g]), TURN, 1.1)
        for g in range(3):
            a, b = stops[g], stops[g + 1]
            u, v = x0 + long * a / n + 0.06, x0 + long * b / n - 0.06
            c.path([(u, y - 0.1), (u, y - 0.2), (v, y - 0.2), (v, y - 0.1)], color=TURN, width=1.0)
            say(c, (u + v) / 2 - (0.0 if g == 2 else 0.25), y - 0.5, str(b - a))
        say(c, x0 - 0.25, y + 0.4, f"{n} teeth", "left")
        say(c, x0 + long + 0.3, y + 0.62, "mean", "right", "mutedtext")
        say(c, x0 + long + 0.3, y + 0.17, f"{n / 3:.2f}", "right")
    say(c, x0 - 0.25, 7.05, "one turn", "left", "mutedtext")
