"""S14, Chapter 8, fig:met-layer-on-layer. One ball and its twelve neighbours in three steps, from above."""

import math

from _s14_08 import COIN, COPPER, IRON, STRUT, around, ball, page

from chb.figlib import FULL, figure

D = 1.25


@figure("s14-08-layer-on-layer", size=(FULL, 2.25), kind="crystal",
        alt="Three drawings of balls from above. First a brown ball with six balls round it, numbers 1 to 6. Then three balls under it that show in the hollows, numbers 7 to 9. "
            "Then three balls above it, numbers 10 to 12.")
def layer_on_layer(c):
    page(c, FULL, 2.25)
    for k, words in enumerate(("6 beside it", "3 under it", "3 above it")):
        x, y = 2.25 + 4.5 * k, 3.15
        beside = sorted(around(x, y, D)[1:], key=lambda p: math.atan2(p[1] - y, p[0] - x) % (2 * math.pi))
        three = [(x + D / math.sqrt(3) * math.cos(math.radians(a)), y + D / math.sqrt(3) * math.sin(math.radians(a))) for a in ((90, 210, 330) if k == 1 else (30, 150, 270))]
        if k == 1:
            for p in three:
                ball(c, p, D / 2, IRON)
            for p in beside:
                ball(c, p, D / 2, COIN, fill=False)
            ball(c, (x, y), D / 2, COPPER, fill=False, width=2.0)
            for n, p in enumerate(three):
                c.text(p, str(7 + n), pos="center", size="footnotesize", halo=True)
            continue
        for n, p in enumerate(beside):
            ball(c, p, D / 2, COIN, pale=k == 2, words=str(n + 1) if k == 0 else None)
        ball(c, (x, y), D / 2, COPPER)
        if k == 2:
            for n, p in enumerate(three):
                ball(c, p, D / 2, IRON, words=str(10 + n))
    for k, words in enumerate(("6 beside it", "3 under it", "3 above it")):
        c.text((2.25 + 4.5 * k, 0.42), STRUT + words)
