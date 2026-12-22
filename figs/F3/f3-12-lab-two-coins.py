"""F3, Chapter 12, fig:awt-lab-two-coins. The three weighings of the home lab: ten light coins, ten heavy ones and the closed bag. Simulated."""

from _f3_12 import OTHER, tint
from _f3_12_lab import DISPLAY, coin

from chb.figlib import FULL, figure


def scale(c, x, words, w=5.6):
    c.polygon([(x - w / 2, 0), (x + w / 2, 0), (x + w / 2 - 0.25, 1.3), (x - w / 2 + 0.25, 1.3)], fill=tint("muted", 0.8), width=0.9)
    c.polygon([(x - 1.2, 0.25), (x + 1.2, 0.25), (x + 1.2, 1.05), (x - 1.2, 1.05)], fill="#FFFFFF", width=0.6)
    c.text((x, 0.65), words)
    c.segment((x - w / 2, 1.5), (x + w / 2, 1.5), width=2.0)


@figure("f3-12-lab-two-coins", size=(FULL, 1.9), kind="apparatus",
        alt="Three kitchen scales. The first carries ten small coins and shows 23 grams, the second ten larger coins and 39 grams, the third a "
            "closed paper bag with a question mark and 29 grams.")
def lab_two_coins(c):
    for i, (n, words) in enumerate((("light", "23 g"), ("heavy", "39 g"), ("bag", f"{DISPLAY['A']} g"))):
        x = 7.0 * i
        scale(c, x, words)
        if n == "bag":
            c.polygon([(x - 1.2, 1.6), (x + 1.2, 1.6), (x + 1.25, 3.9), (x - 1.25, 3.9)], fill=tint(OTHER, 0.7), color=OTHER, width=0.9)
            c.polygon([(x - 1.25, 3.9), (x + 1.25, 3.9), (x + 1.25, 3.45), (x - 1.25, 3.45)], fill=tint(OTHER, 0.5), color=OTHER, width=0.9)
            c.text((x, 2.5), "?", size="large")
        else:
            r = 0.36 if n == "heavy" else 0.27
            for k in range(10):
                coin(c, x + (k % 5 - 2) * 0.86, 1.6 + r + (k // 5) * 2.05 * r, n == "heavy")
        c.text((x, -0.55), {"light": "ten of the light kind", "heavy": "ten of the heavy kind", "bag": "ten, mixed"}[n])
