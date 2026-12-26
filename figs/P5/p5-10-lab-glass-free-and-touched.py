"""P5, Chapter 10, fig:wid-lab-glass. The table of the lab: the glass on its towel, free and touched."""

import math

from _p5_10 import FULL, GREY, MEET, W, figure, page, rect, say, says

H = 2.6
SKIN = "#B08968"


def scene(c, x, touched):
    c.rounded_rect(x - 1.6, 1.5, x + 1.6, 1.78, 0.1, color="#8FA6B8", fill="#D8E3EA", width=0.9)
    c.rounded_rect(x - 1.6, 1.78, x + 1.6, 2.06, 0.1, color="#8FA6B8", fill="#D8E3EA", width=0.9)
    c.polygon([(x - 0.8, 4.5), (x - 0.62, 2.08), (x + 0.62, 2.08), (x + 0.8, 4.5)], color=GREY, fill="#F4F8FB", width=2.6)
    c.segment((x - 3.1, 4.55), (x - 1.22, 3.95), color="#A0703C", width=3.2)
    c.circle((x - 1.05, 3.88), 0.2, n=24, color="#A0703C", fill="#C89B62", width=1.0)
    if touched:
        c.segment((x + 1.9, 4.35), (x + 0.97, 4.02), color=SKIN, width=9)
        c.circle((x + 0.94, 4.0), 0.15, n=20, color=SKIN, fill=SKIN)
    else:
        for r in (0.35, 0.65, 0.95):
            c.path([(x + 0.85 + r * math.cos(t / 10), 3.6 + r * math.sin(t / 10)) for t in range(-8, 9)], color=MEET, width=1.1)
    rect(c, x + 2.0, 1.52, x + 2.85, 1.66, GREY, "#4B5563", 0.8)


@figure("p5-10-lab-glass-free-and-touched", size=(FULL, H), kind="apparatus",
        alt="Two pictures of one table. A glass with a thick wall stands on a folded towel, away from the edge of the table, and a phone lies flat beside it. On the left a wooden spoon touches the side of the glass, and the glass rings. On the right a finger also touches the outside of the glass, a little below the rim.")
def draw(c):
    page(c, FULL, H)
    c.segment((0.2, 1.48), (W - 0.2, 1.48), color=GREY, width=2.0)
    for x, touched, words in ((3.5, False, "tap softly, and let it ring"), (10.0, True, "tap, and a finger comes at once")):
        scene(c, x, touched)
        say(c, x, 6.1, words, size="normalsize")
        say(c, x, 1.05, "folded towel", color=GREY)
        say(c, x + 2.45, 1.05, "phone", color=GREY)
        say(c, x - 2.3, 4.95, "wooden spoon", color=GREY)
    say(c, 11.15, 5.15, ["below the rim,", "never on the edge"], color=GREY)
    says(c, W - 0.2, 0.3, "drawn, not to scale")
