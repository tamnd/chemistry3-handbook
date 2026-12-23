"""B1, Chapter 3, fig:ami-lab-curd. The first grains, the curd in the filter, the thin layer on a plate."""

import math

import numpy as np
from _b1 import STRUT, page

from chb.figlib import FULL, figure

COLOURS = "real"
GLASS, MILK, WHEY, CURD, EDGE, PAPER = "#8FA3B1", "#FBF8EE", "#EFE8B4", "#FFFDF6", "#C9BF9F", "#D9B98A"


def cup(c, x, y, w, h, fill, colour):
    """A cup from the side, open at the top, filled to the share fill."""
    slope = 0.1 * w
    inner = [(x - w / 2 + slope, y + 0.08), (x + w / 2 - slope, y + 0.08), (x + w / 2 - slope + slope * fill, y + h * fill), (x - w / 2 + slope - slope * fill, y + h * fill)]
    c.polygon(inner, fill=colour, color=None)
    c.path([(x - w / 2, y + h), (x - w / 2 + slope, y), (x + w / 2 - slope, y), (x + w / 2, y + h)], color=GLASS, width=2.0)


def grain(c, x, y, r, rng):
    t = np.linspace(0, 2 * math.pi, 9, endpoint=False) + rng.uniform(0, 1)
    s = r * rng.uniform(0.7, 1.15, 9)
    c.polygon([(x + a * math.cos(b), y + 0.8 * a * math.sin(b)) for a, b in zip(s, t)], fill=CURD, color=EDGE, width=0.5)


@figure("b1-03-lab-curd-in-filter", size=(FULL, 2.4), kind="apparatus",
        alt="Three drawings. 1: a cup with a pale yellow liquid and many small white grains in it. 2: a sieve with two paper filters stands on a cup, "
            "white curd lies in the filter, and a yellowish liquid drips into the cup. 3: a plate from above, with the open filter and a thin "
            "white layer of curd on it.")
def draw(c):
    page(c, FULL, 2.4)
    rng = np.random.default_rng(8)
    for k, x in enumerate((2.2, 6.75, 11.25)):
        c.circle((x - 1.75, 5.65), 0.24, n=48, fill=None, color="ink", width=0.9)
        c.text((x - 1.75, 5.65), str(k + 1))
    cup(c, 2.2, 0.9, 3.0, 3.6, 0.72, "#F6F1D2")
    for _ in range(80):
        v = rng.uniform(0.12, 0.66)
        half = 1.2 + 0.3 * v - 0.15
        grain(c, 2.2 + rng.uniform(-half, half), 0.9 + 3.6 * v, rng.uniform(0.05, 0.13), rng)
    c.segment((0.4, 0.86), (4.0, 0.86), color=GLASS, width=1.0)
    x = 6.75
    cup(c, x, 0.9, 2.6, 2.5, 0.42, WHEY)
    c.segment((x - 1.8, 0.86), (x + 1.8, 0.86), color=GLASS, width=1.0)
    t = np.linspace(math.pi, 2 * math.pi, 41)
    c.polygon([(x - 1.35, 4.75), (x - 0.45, 3.15), (x + 0.45, 3.15), (x + 1.35, 4.75)], fill="#F3E3C6", color=PAPER, width=1.2)
    c.polygon([(x - 1.0, 4.1), (x - 0.42, 3.2), (x + 0.42, 3.2), (x + 1.0, 4.1), (x + 0.6, 4.25), (x + 0.1, 4.12), (x - 0.4, 4.28), (x - 0.75, 4.13)], fill=CURD, color=EDGE, width=0.7)
    c.path([(x + 1.5 * math.cos(a), 4.55 + 1.55 * math.sin(a)) for a in t], color="#6C7A86", width=1.6, dash="dotted")
    c.path([(x - 2.05, 4.55), (x + 1.5, 4.55)], color="#6C7A86", width=2.4)
    for y in (2.72, 2.3):
        c.circle((x, y), 0.06, n=20, fill="#D9CE7A", color=None)
    x, y = 11.25, 2.9
    c.circle((x, y), 1.95, n=96, fill="#EEF1F3", color=GLASS, width=1.4)
    c.circle((x, y), 1.55, n=96, fill="#F8FAFB", color="#C6D0D8", width=0.8)
    a = np.linspace(0, 2 * math.pi, 96, endpoint=False)
    c.polygon([(x + (1.4 + 0.035 * math.cos(24 * b)) * math.cos(b), y + (1.4 + 0.035 * math.cos(24 * b)) * math.sin(b)) for b in a], fill="#F0DDBB", color=PAPER, width=1.0)
    c.polygon([(x + (1.02 + 0.06 * math.sin(3 * b) + 0.05 * math.cos(7 * b)) * math.cos(b), y + (1.02 + 0.06 * math.sin(3 * b) + 0.05 * math.cos(7 * b)) * math.sin(b)) for b in a],
              fill=CURD, color=EDGE, width=0.7)
    for _ in range(26):
        r, b = 0.85 * math.sqrt(rng.random()), rng.uniform(0, 2 * math.pi)
        c.segment((x + r * math.cos(b), y + r * math.sin(b)), (x + r * math.cos(b) + 0.09, y + r * math.sin(b) + 0.03), color="#DDD3B3", width=0.8)
    for x, words in ((2.2, "white grains"), (6.75, "curd in two filters"), (11.25, "a thin layer dries")):
        c.text((x, 0.4), STRUT + words, color="mutedtext")
