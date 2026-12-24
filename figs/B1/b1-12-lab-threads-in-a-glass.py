"""B1, Chapter 12, fig:dna-lab-glass. The glass of the lab with its two layers, as one may see it."""

import numpy as np
from _b1 import page
from _b1_12 import GREY, say
from chb.figlib import FULL, figure

H = 2.85


@figure("b1-12-lab-threads-in-a-glass", size=(FULL, H), kind="apparatus",
        alt="A narrow glass with a red layer below and a clear layer of the same height above it. At the border stands a white cloud, and white threads rise from it into the clear layer, with small round bubbles between them. Lines lead to the words clear layer, alcohol with water; threads with bubbles; border; red juice with soap and salt.")
def f(c):
    page(c, FULL, H)
    x0, x1, foot, border, top, rim = 3.2, 5.4, 0.45, 2.75, 5.15, 6.7
    c.polygon([(x0, foot), (x1, foot), (x1, border), (x0, border)], color=None, fill="#F0A49E")
    c.polygon([(x0, border), (x1, border), (x1, top), (x0, top)], color=None, fill="#DCE9F1")
    c.segment((x0, top), (x1, top), color="#9DB4C4", width=0.9)
    rng = np.random.default_rng(21)
    for k in range(26):
        q = (x0 + 0.22 + (x1 - x0 - 0.44) * k / 25, border + 0.06 + 0.05 * rng.normal())
        c.circle(q, rng.uniform(0.12, 0.2), color=None, fill="#F8FAFC")
    for k in range(15):
        x = x0 + 0.38 + (x1 - x0 - 0.76) * k / 14
        t = np.linspace(0, 1, 18)
        way = np.clip(x + np.cumsum(rng.normal(0, 0.03, 18)) + 0.09 * np.sin(5 * t + k), x0 + 0.14, x1 - 0.14)
        pts = np.stack([way, border + 0.05 + rng.uniform(0.7, 1.75) * t], axis=1)
        c.path(pts, color="#B4BCC6", width=2.0)
        c.path(pts, color="white", width=1.3)
    for _ in range(11):
        c.circle((rng.uniform(x0 + 0.3, x1 - 0.3), border + rng.uniform(0.3, 1.7)), rng.uniform(0.045, 0.085), color="#7B93A5", width=0.7, fill="white")
    c.path([(x0, rim), (x0, foot), (x1, foot), (x1, rim)], color="ink", width=1.5)
    for y, words in ((4.75, "clear layer: alcohol with water"), (3.75, "white threads or a cloud, with bubbles"), (border, "the border"), (1.5, "red juice with soap and salt")):
        c.segment((x1 + 0.1 if y != 3.75 else x1 - 0.35, y), (6.2, y), color=GREY, width=0.7)
        say(c, 6.35, y, words, "ink", "right")
