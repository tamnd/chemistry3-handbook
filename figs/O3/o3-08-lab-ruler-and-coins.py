"""O3, Chapter 8, fig:kie-lab. The lab from the side: hand, table, ruler, coins, and a phone that stands."""

import numpy as np
from _o3_08 import FULL, GREY, HEAVY, LIGHT, OUT, both, figure, lines, page, say, tint
@figure("o3-08-lab-ruler-and-coins", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="A table from the side. A hand presses the ruler on the table. 15 centimetres stick out over the edge, and a coin is held on the end by "
            "tape that goes all the way round. An arrow of a few centimetres shows the swing. A phone stands on its own stand on the other side.")
def lab(c):
    page(c, FULL, 2.55)
    y = 3.1
    c.polygon([(0.2, y - 0.4), (5.4, y - 0.4), (5.4, y), (0.2, y)], fill=tint(OUT, 0.8), color=OUT, width=1.0)
    for x in (0.7, 4.8):
        c.segment((x, y - 0.4), (x, 0.4), color=OUT, width=2.2)
    for s in (-0.55, 0.55):
        c.path([(5.4 + 4.2 * t, y + 0.08 + s * t * t) for t in np.linspace(0, 1, 20)], color=GREY, width=0.8, dash="dashed")
    c.polygon([(1.6, y), (9.6, y), (9.6, y + 0.15), (1.6, y + 0.15)], fill=tint(LIGHT, 0.7), color=LIGHT, width=0.9)
    c.rounded_rect(8.85, y + 0.17, 9.45, y + 0.33, 0.05, fill=tint(GREY, 0.4), color="ink", width=0.9)
    c.rounded_rect(8.98, y - 0.06, 9.32, y + 0.4, 0.04, color=HEAVY, width=1.3)
    c.arrow((9.95, y - 0.6), (9.95, y + 0.75), color="accent", width=1.1, both=True)
    say(c, 10.1, y + 0.85, "a few cm only", "accent", "right")
    skin = tint(OUT, 0.88)
    arm = [(0.75, y + 1.95), (2.5, y + 0.85), (3.1, y + 0.66), (3.7, y + 0.62), (4.35, y + 0.46), (4.95, y + 0.34), (5.08, y + 0.25), (4.95, y + 0.17),
           (2.75, y + 0.17), (2.35, y + 0.27), (0.4, y + 1.35)]
    c.polygon(arm, fill=skin, color="ink", width=1.1)
    c.path([(3.05, y + 0.46), (3.6, y + 0.4), (4.05, y + 0.28), (4.12, y + 0.2)], color="ink", width=0.9)
    c.polygon([(0.55, y + 2.25), (1.65, y + 1.55), (1.2, y + 0.72), (0.12, y + 1.35)], fill=tint(GREY, 0.75), color="ink", width=1.1)
    say(c, 3.6, y + 1.25, "the hand presses")
    c.arrow((5.4, y - 0.85), (9.15, y - 0.85), color="ink", width=0.8, both=True)
    say(c, 7.2, y - 1.15, "15 cm, always the same")
    say(c, 8.6, y + 1.6, "coin, and tape all the way round")
    c.arrow((8.9, y + 1.32), (9.12, y + 0.46), color="ink", width=0.8)
    c.rounded_rect(11.75, 1.95, 12.0, 3.55, 0.07, fill=tint(GREY, 0.6), color="ink", width=1.0)
    c.path([(12.0, 2.5), (12.5, 1.95), (11.55, 1.95)], color="ink", width=1.1)
    c.polygon([(11.1, 1.6), (13.2, 1.6), (13.2, 1.95), (11.1, 1.95)], fill=tint(GREY, 0.85), color=GREY, width=0.9)
    lines(c, 12.15, 1.2, ["the phone stands", "by itself"])
    say(c, 6.6, 0.35, "no face near this end", "mutedtext", "right")
