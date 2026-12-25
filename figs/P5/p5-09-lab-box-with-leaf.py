"""P5, Chapter 9, fig:cfl-lab-setup. The table of the leaf lab, seen from above."""

import math

from _p5_09 import FULL, GREY, W, figure, page, say, says, tint, visible

H = 2.7


@figure("p5-09-lab-box-with-leaf", size=(FULL, H), kind="apparatus",
        alt="A table seen from above. On the left stands a room lamp under a white cover. A double arrow marks at least half a metre to the box on the right. A leaf is taped flat before the slit in the front wall of the box. In the back wall is the film, and behind it lies the phone. In the box the straight light goes to the film, and a scale on the front wall lies to the right of the slit.")
def draw(c):
    page(c, FULL, H)
    c.circle((1.6, 3.9), 1.0, color=GREY, width=1.2, fill="#FBF3CF")
    say(c, 1.6, 3.9, "lamp", pos="center")
    say(c, 1.6, 2.5, "white cover,", pos="center", size="small")
    say(c, 1.6, 2.08, "nobody takes it off", pos="center", size="small")
    x0, x1, lo, hi = 7.0, 11.2, 2.0, 5.2
    slit = 4.35
    c.polygon([(x0, lo), (x1, lo), (x1, hi), (x0, hi)], color="ink", width=1.6, fill="#F1ECE2")
    c.segment((x0, slit - 0.1), (x0, slit + 0.1), color="white", width=3.2)
    c.segment((x1, slit - 0.45), (x1, slit + 0.45), color="#5B8DB8", width=4.0)
    c.arrow((2.75, slit), (x0 - 0.35, slit), color="#C9A400", width=1.4)
    c.segment((x0, slit), (x1, slit), color="#C9A400", width=1.0)
    for nm in (450, 550, 660):
        d = (x1 - x0) * math.tan(math.asin(nm * 500 / 1e6))
        y = slit - d
        c.segment((x0 + 0.06, y - 0.07), (x0 + 0.06, y + 0.07), color=visible(nm), width=3.0)
        c.segment((x1, slit), (x0 + 0.1, y), color=visible(nm), width=0.7, dash="dashed")
    c.path([(x0 - 0.16, slit - 0.5), (x0 - 0.24, slit), (x0 - 0.16, slit + 0.5)], color="#3F8A2E", width=4.0)
    say(c, x0 - 0.45, 5.65, "leaf before the slit", pos="center", color="#2F6B1F")
    c.segment((x0 - 0.35, 5.42), (x0 - 0.22, slit + 0.55), color="mutedtext", width=0.5)
    say(c, x0 - 0.2, 2.95, "scale", pos="left")
    say(c, 9.2, 4.85, "box", pos="center")
    say(c, x1 + 0.15, 5.3, "film")
    c.segment((x1 + 0.25, 5.1), (x1 + 0.05, slit + 0.45), color="mutedtext", width=0.5)
    c.rounded_rect(x1 + 0.35, slit - 0.85, x1 + 0.7, slit + 0.75, 0.08, color="ink", width=1.0, fill=tint(GREY, 0.6))
    say(c, x1 + 0.82, slit - 0.05, "phone")
    c.arrow((2.65, 1.45), (x0 - 0.1, 1.45), color="mutedtext", width=0.9, both=True)
    say(c, 4.8, 1.05, "at least half a metre", pos="center")
    c.segment((2.6, 1.3), (2.6, 3.7), color="mutedtext", width=0.4, dash="dotted")
    c.segment((x0, 1.3), (x0, 1.95), color="mutedtext", width=0.4, dash="dotted")
    say(c, 0.4, 6.35, "seen from above", color="mutedtext")
    say(c, W - 0.3, 6.35, "never the Sun, never a laser", pos="left", color="#BE123C")
    says(c, W - 0.3, 0.4, "drawn, not to scale")
