"""B2, Chapter 4, fig:nad-two-become-one. Two electrons come together and leave one after the other."""

from _b2_04 import ELECTRON, GREY, IRON, bend, electron, page, say, tint, tray
from chb.figlib import FULL, figure

H = 2.3


@figure("b2-04-where-two-become-one", size=(FULL, H), kind="drawing",
        alt="From left to right. A round tray NADH with two blue dots gives both at once to a square tray, the flavin. From there a row of six "
            "diamonds leads on, the clusters. One dot is on the third diamond and one still on the flavin, and thin arrows go from diamond to "
            "diamond. At the end is the next carrier.")
def draw(c):
    page(c, FULL, H)
    c.rounded_rect(2.75, 0.75, 12.0, 4.7, 0.5, color="light", width=1.0, fill=tint(GREY, 0.94))
    say(c, 7.4, 1.15, "one enzyme", color="mutedtext")
    tray(c, 1.1, 2.9, True, False, 0.5, "NADH")
    c.arrow((1.75, 2.9), (3.2, 2.9), color=ELECTRON, width=2.4)
    say(c, 2.2, 3.35, "2 together", color=ELECTRON)
    tray(c, 3.85, 2.9, False, True, 0.5, "flavin")
    electron(c, 3.85, 2.9)
    xs = [5.45 + 1.15 * k for k in range(6)]
    for k, x in enumerate(xs):
        y = 2.9 + (0.25 if k % 2 else -0.05)
        c.polygon([(x + 0.33 * u, y + 0.33 * v) for u, v in ((0, 1), (1, 0), (0, -1), (-1, 0))], fill="#FFEDD5", color=IRON, width=1.3)
        if k == 2:
            electron(c, x, y)
        a = 4.35 if k == 0 else xs[k - 1] + 0.3
        bend(c, (a, 3.15), (x - 0.25, y + 0.32), 0.16, ELECTRON, 1.0)
    bend(c, (xs[-1] + 0.3, 3.3), (12.25, 3.05), 0.16, ELECTRON, 1.0)
    say(c, (xs[1] + xs[3]) / 2, 3.95, "one after the other", color=ELECTRON)
    say(c, (xs[1] + xs[4]) / 2, 2.1, "clusters")
    c.circle((12.65, 2.9), 0.36, fill="white", color=ELECTRON, width=1.3, dash="dashed")
    say(c, 12.65, 2.2, "next")
