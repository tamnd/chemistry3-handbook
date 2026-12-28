"""B2, Chapter 11, fig:mtc-acid-bath. The acid bath of 1966 in three pictures."""

import math

from _b2_11 import ELECTRON, GREY, PROTON, SMALL, adp, atp, bend, page, phosphate, proton, say, small, tint
from chb.figlib import FULL, figure

H = 3.0


@figure("b2-11-acid-bath", size=(FULL, H), kind="story",
        alt="Three pictures of a round sac with two wheels in its wall, heads outward. First: the water is acidic, pH 4, and the hydrogen ions go in "
            "until the inside has pH 4 too. Second: the water around the sac is now basic, pH 8, and the inside still has pH 4. Third: hydrogen ions "
            "stream out through the wheels, and ATP appears beside the heads. A line below says that all three are in the dark.")
def draw(c):
    page(c, FULL, H)
    acid, base = tint(PROTON, 0.82), tint(ELECTRON, 0.86)
    for k, (x, out, inn, t) in enumerate(((2.3, acid, acid, "1. a rest in acid water"), (6.8, base, acid, "2. into basic water"), (11.3, base, acid, "3. a moment later"))):
        c.rounded_rect(x - 2.1, 1.05, x + 2.1, 6.75, 0.15, fill=out, color=GREY, width=1.0)
        say(c, x, 7.15, r"\textbf{" + t + "}")
        c.circle((x, 3.95), 1.35, fill=tint(GREY, 0.45), color=GREY, width=1.2)
        c.circle((x, 3.95), 1.13, fill=inn, color=GREY, width=1.2)
        for turn in (150, 30):
            a = math.radians(turn)
            small(c, x + 1.24 * math.cos(a), 3.95 + 1.24 * math.sin(a), turn, 0.33)
        say(c, x, 6.4, "outside: pH " + ("4", "8", "8")[k], color=(PROTON, ELECTRON, ELECTRON)[k])
        say(c, x, 3.95, "pH 4", color=PROTON)
        for u, v in ((-0.5, 0.55), (0.0, 0.7), (0.5, 0.5), (-0.65, -0.3), (0.0, -0.6), (0.6, -0.4)):
            proton(c, x + u, 3.95 + v)
    for u, v in ((0.55, 2.2), (1.2, 1.7), (2.3, 1.5), (3.4, 1.75), (4.05, 2.3), (0.6, 3.5), (4.0, 3.5), (2.3, 5.85)):
        proton(c, u, v)
    c.arrow((1.0, 2.35), (1.5, 2.9), color=PROTON, width=1.6)
    c.arrow((3.6, 2.35), (3.1, 2.9), color=PROTON, width=1.6)
    c.arrow((2.3, 1.75), (2.3, 2.55), color=PROTON, width=1.6)
    for s in (-1, 1):
        x = 11.3 + s * 1.55
        bend(c, (11.3 + s * 0.8, 4.0), (11.3 + s * 1.75, 3.75), s * 0.1, PROTON, 1.8)
        atp(c, 11.3 + s * 1.72, 5.75, 0.24, "")
        say(c, 11.3 + s * 1.0, 5.7, "ATP", size=SMALL)
        proton(c, x + s * 0.4, 3.55)
    adp(c, 5.25, 2.0, 0.24, "")
    phosphate(c, 5.75, 1.9, 0.08, "")
    say(c, 6.0, 1.95, "ADP and phosphate", "right", size=SMALL)
    say(c, 6.8, 0.5, "all three in the dark: no light, no food, no electron that runs", color="mutedtext")
