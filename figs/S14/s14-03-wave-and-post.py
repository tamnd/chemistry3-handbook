"""S14, Chapter 3, fig:brg-wave-and-post. Long waves close behind a thin post, short waves leave a calm place behind a wall."""

import math

from _s14_03 import FILL, STEEL, STRUT, page, tint

from chb.figlib import FULL, figure

WATER = "#2B6CB0"


@figure("s14-03-wave-and-post", size=(FULL, 2.6), kind="drawing",
        alt="Two pieces of water from above, with waves that move to the right. On the left the waves are long, and behind a thin post their lines go on straight, without a gap. On the right the waves are short, and behind a long wall there is a calm place with no lines. At the two ends of the wall the lines bend a little into it.")
def wave_and_post(c):
    page(c, FULL, 2.6)
    for x0, words in ((0.1, "long waves, thin post"), (6.93, "short waves, wide wall")):
        c.rounded_rect(x0, 0.75, x0 + 6.43, 6.4, 0.1, color="muted", width=0.8, fill=tint(WATER, 0.88), layer=FILL)
        c.text((x0 + 3.21, 0.32), STRUT + words)
        c.arrow((x0 + 0.35, 6.05), (x0 + 1.5, 6.05), color="ink", width=1.4)
    mid = 3.5
    for k in range(4):
        x = 1.05 + 1.5 * k
        c.segment((x, 0.95), (x, 5.75), color=WATER, width=2.4)
        c.segment((x + 0.75, 0.95), (x + 0.75, 5.75), color=tint(WATER, 0.55), width=1.0)
    c.circle((3.0, mid), 0.11, color="ink", fill=STEEL, width=0.9)
    left, wall, half, step = 6.93, 8.95, 1.35, 0.42
    c.path([(wall - 0.09, mid - half), (wall + 0.09, mid - half), (wall + 0.09, mid + half), (wall - 0.09, mid + half)], closed=True, color="ink", width=0.9, fill=STEEL)
    k = 0
    while left + 0.35 + k * step < wall - 0.15:
        c.segment((left + 0.35 + k * step, 0.95), (left + 0.35 + k * step, 5.75), color=WATER, width=1.6)
        k += 1
    for j in range(1, 11):
        r = j * step - 0.1
        x = wall + r
        if x > left + 6.25:
            break
        for s in (1, -1):
            end = mid + s * half
            c.segment((x, end), (x, 5.75 if s > 0 else 0.95), color=WATER, width=1.6)
            bend = min(34.0, math.degrees(math.asin(min(1.0, 0.62 * half / r))))
            a = [math.radians(bend * i / 14) for i in range(15)]
            c.path([(wall + r * math.cos(t), end - s * r * math.sin(t)) for t in a], color=tint(WATER, 0.5), width=1.0)
