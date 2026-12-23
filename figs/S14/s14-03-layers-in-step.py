"""S14, Chapter 3, fig:brg-layers-in-step. Three angles, the waves of four layers at each of them, and the counter."""

import math

from _s14_03 import LAMBDA, MARK, RAY, SALT, STRUT, along, page, tint, wave

from chb.figlib import FULL, figure

ANGLES = (8.5, 11.247, 14.0)


@figure("s14-03-layers-in-step", size=(FULL, 3.1), kind="crystal",
        alt="Three columns for the angles 8.5, 11.2 and 14 degrees. At the top a beam falls on four layers. Below are the waves from layers 1 to 4. At 8.5 and at 14 degrees each wave is shifted against the one before. At 11.2 degrees all four stand hill over hill. The bar of the counter is full at 11.2 degrees and almost empty at the other two.")
def layers_in_step(c):
    page(c, FULL, 3.1)
    d = SALT / 2
    for k, a in enumerate(ANGLES):
        x = 1.35 + 4.15 * k
        late = 2 * d * math.sin(math.radians(a)) / LAMBDA
        mid = (x + 1.8, 6.55)
        for j in range(4):
            c.segment((x, 6.55 - 0.22 * j), (x + 3.6, 6.55 - 0.22 * j), color="muted", width=1.6 if j == 0 else 1.1)
        c.segment(along(mid, 180 - a, 1.75), mid, color=RAY, width=1.6)
        c.arrow(mid, along(mid, a, 1.75), color=RAY, width=1.6)
        c.text((x + 1.8, 7.35), STRUT + f"{a:.1f}°" if k == 1 else STRUT + f"{a:g}°")
        for j in range(4):
            wave(c, x, x + 3.6, 5.1 - 0.72 * j, 1.2, 0.27, late=j * late, width=1.4)
        for t in range(3):
            u = x + 1.2 * (t + 0.25)
            c.segment((u, 5.5), (u, 2.55), color="muted", width=0.5, dash="dashed")
        # the height of the sum of 400 layers would be zero beside the angle; the bar is for the four layers of the picture
        s = abs(math.sin(4 * math.pi * late) / math.sin(math.pi * late)) if abs(late - round(late)) > 1e-3 else 4.0
        part = (s / 4) ** 2
        c.rounded_rect(x, 1.35, x + 3.6, 1.8, 0.05, color="ink", width=0.9, fill="white")
        c.path([(x, 1.35), (x + 3.6 * part, 1.35), (x + 3.6 * part, 1.8), (x, 1.8)], closed=True, color=None, fill=MARK)
        c.text((x + 1.8, 0.7), STRUT + "counter", color="mutedtext")
        assert part == 1 if k == 1 else part < 0.05
        c.segment((x, 1.35), (x, 1.8), color=tint(MARK, 0.2), width=1.4)
    for j in range(4):
        c.text((1.15, 5.1 - 0.72 * j), STRUT + f"layer {j + 1}", pos="left", gap=0, size="small")
