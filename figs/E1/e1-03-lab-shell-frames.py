"""E1, Chapter 3, fig:tee-lab-frames. The lab with five pieces of shell in four pictures."""

import random

from _e1 import page, tint
from _e1_03 import STRUT
from _e1_08 import cup, frame

from chb.figlib import FILL, FULL, figure

SHELL, PASTE, PAPER = "#B45309", "#0284C7", "#94A3B8"


def shell(c, x, y, w=0.55):
    c.path([(x - w / 2, y), (x - w / 4, y + 0.14), (x + w / 4, y + 0.14), (x + w / 2, y), (x + w / 4, y + 0.06), (x - w / 4, y + 0.06)], closed=True, color=SHELL, width=0.8,
           fill=tint(SHELL, 0.7))


@figure("e1-03-lab-shell-frames", size=(FULL, 3.6), kind="apparatus",
        alt="Four pictures. The evening: three lids, on the first two pieces of shell under paste, on the second two pieces under wet paper, on the third one piece under wet paper. "
            "The morning: all pieces are wiped and rinsed. The cups: A1, A2, B1 and B2 hold vinegar, C holds water, and each cup is marked not for drinking. The look: the same bubbles are drawn on A and on B, "
            "none on C.")
def frames(c):
    page(c, FULL, 3.6)
    boxes = ((0.2, 4.75, 6.6, 8.3, "the evening"), (6.85, 4.75, 13.25, 8.3, "the morning"), (0.2, 0.2, 6.6, 3.75, "the cups"), (6.85, 0.2, 13.25, 3.75, "after one and five minutes"))
    for k, (x0, y0, x1, y1, t) in enumerate(boxes):
        frame(c, x0, y0, x1, y1, t, k + 1)
    for x, words, n, colour in ((1.4, "A1, A2", 2, PASTE), (3.6, "B1, B2", 2, PAPER), (5.5, "C", 1, PAPER)):
        w = 0.85 if n == 2 else 0.55
        c.path([(x - w, 6.35), (x - w, 6.1), (x + w, 6.1), (x + w, 6.35)], color="#6B7280", width=1.2)
        for i in range(n):
            u = x + (i - 0.5) * 0.8 * (n - 1)
            c.rounded_rect(u - 0.36, 6.15, u + 0.36, 6.55, 0.12, color=colour, width=0.8, fill=tint(colour, 0.65), layer=FILL)
            shell(c, u, 6.27)
        c.text((x, 5.7), STRUT + words)
        c.text((x, 7.3), STRUT + ("paste" if colour == PASTE else "wet paper"))
    c.text((3.4, 5.15), STRUT + "one night, out of reach", color="mutedtext")
    # wiped and rinsed
    c.rounded_rect(8.0, 7.5, 9.6, 7.75, 0.08, color="#6B7280", width=0.9, fill=tint("#6B7280", 0.7))
    c.rounded_rect(9.35, 7.15, 9.62, 7.75, 0.08, color="#6B7280", width=0.9, fill=tint("#6B7280", 0.7))
    c.path([(9.42, 7.15), (9.42, 5.85), (9.55, 5.85), (9.55, 7.15)], closed=True, color="#0284C7", width=0.7, fill=tint("#0284C7", 0.65))
    shell(c, 9.48, 5.68, 0.75)
    c.text((11.65, 7.0), STRUT + "wipe,")
    c.text((11.65, 6.55), STRUT + "rub all alike,")
    c.text((11.65, 6.1), STRUT + "rinse")
    c.text((10.05, 5.15), STRUT + "paper with paste: into the bin", color="mutedtext")
    dice = random.Random(4)
    dots = [(dice.uniform(-0.28, 0.28), dice.uniform(0.0, 0.62)) for _ in range(11)]
    for k, x0 in ((2, 0.2), (3, 6.85)):
        for i, name in enumerate(("A1", "A2", "B1", "B2", "C")):
            x = x0 + 0.72 + 1.24 * i
            cup(c, x - 0.5, 1.8, 1.0, 1.35, 0.72, tint("#0284C7" if name == "C" else "#CA8A04", 0.72))
            shell(c, x, 1.93, 0.5)
            c.text((x, 1.4), STRUT + name)
            if k == 3 and name != "C":
                for u, v in dots:
                    c.circle((x + 0.9 * u, 2.11 + v * 0.75), 0.045, color="ink", width=0.5, fill="white")
    c.text((2.78, 0.95), STRUT + "20 mL vinegar each", color="mutedtext")
    c.text((5.88, 0.95), STRUT + "water", color="mutedtext")
    c.text((3.4, 0.48), STRUT + "on each cup: not for drinking")
    c.text((10.05, 0.7), STRUT + "count on a photo", color="mutedtext")
