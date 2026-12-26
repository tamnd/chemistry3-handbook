"""B1, Chapter 5, fig:fld-opening. An egg in a pan and ribonuclease in a tube: before, hot, and cool again."""

import math

import numpy as np
from _b1 import STRUT, outline, page
from _b1_05 import COLD, HOT, OILY, places, spline, thread
from chb.figlib import FULL, figure

COLOURS = "real"


def pan(c, x, y, white):
    """A dark pan from above with one egg. white: 0 clear, 1 set."""
    c.polygon([(x + 0.8, y - 0.14), (x + 1.5, y - 0.11), (x + 1.5, y + 0.11), (x + 0.8, y + 0.14)], fill="#4B5563", color="#1F2937", width=0.8)
    c.circle((x, y), 0.92, n=90, fill="#6B7280", color="#1F2937", width=1.2)
    c.circle((x, y), 0.8, n=90, fill="#374151", color=None)
    p = spline(outline(x, y, 0.55, seed=8, rough=0.2, n=24), 4)
    c.polygon(p, fill="#FFFFFF" if white else "#7C7D69", color="#D1D5DB" if white else "#9CA08F", width=1.0)
    c.circle((x + 0.05, y + 0.03), 0.23, fill="#F5B324", color="#D08A0B", width=0.8)
    c.circle((x - 0.02, y + 0.11), 0.06, fill="#FBE3A4", color=None)


def tube(c, x, y, hot):
    """A closed end of a test tube with a clear liquid."""
    r, h = 0.36, 1.75
    t = np.radians(np.linspace(180, 360, 24))
    wall = [(x - r, y + h), *[(x + r * math.cos(a), y + r * math.sin(a)) for a in t], (x + r, y + h)]
    low = [(x - r, y + 1.1), *[(x + r * math.cos(a), y + r * math.sin(a)) for a in t], (x + r, y + 1.1)]
    c.path(low, color=None, fill="#DCEEF9", closed=True)
    c.segment((x - r, y + 1.1), (x + r, y + 1.1), color="#7DB7E8", width=0.9)
    c.path(wall, color="ink", width=1.1)
    if hot:
        for k in (-0.2, 0.05, 0.25):
            c.path([(x + k, y + 1.3), (x + k + 0.06, y + 1.5), (x + k - 0.04, y + 1.7), (x + k + 0.04, y + 1.95)], color="muted", width=0.8, smooth=True)


def lens(c, x, y, r=0.75):
    c.circle((x, y), r, n=80, fill="white", color="muted", width=0.9)


def folded(c, x, y, s=0.17, turn=0.0):
    thread(c, places(x, y, s, turn), width=1.5, halo=0.6, n=6)


def loose(c, x, y, seed, w=1.15, h=0.28):
    rng = np.random.default_rng(seed)
    u = np.linspace(-w / 2, w / 2, 9)
    thread(c, np.stack([x + u, y + h * np.where(np.arange(9) % 2, 1, -1) * rng.uniform(0.4, 1, 9)], axis=1), width=1.5, halo=0.6, n=6)


@figure("b1-05-opening-egg-and-tube", size=(FULL, 2.85), kind="story",
        alt="Two rows with three pictures each: before, hot, and cool again. Upper row: an egg in a dark pan. Its white is clear at first, then white, and it stays "
            "white. Small circles beside it show folded balls first and then a net of threads, twice. Lower row: a glass tube with a clear liquid, and it is "
            "clear in all three pictures. The circles show a folded thread, an open one, and a folded one again.")
def draw(c):
    page(c, FULL, 2.85)
    xs = (0.95, 5.35, 9.75)
    for k, (x, word, colour) in enumerate(zip(xs, ("before", "hot", "cool again"), (COLD, HOT, COLD))):
        c.text((x + 1.1, 6.9), STRUT + word, color=colour)
        pan(c, x + 0.15, 5.35, k > 0)
        lens(c, x + 2.45, 5.35)
        if k == 0:
            for a, b, t in ((-0.35, 0.3, 0), (0.36, 0.22, 50), (0.0, -0.38, 100)):
                folded(c, x + 2.45 + a, 5.35 + b, 0.105, t)
        else:
            for a, b, seed in ((0.0, 0.38, 2), (0.05, 0.02, 5), (-0.02, -0.36, 9)):
                loose(c, x + 2.45 + a, 5.35 + b, seed + 20 * k, 0.95, 0.26)
            for a, b in ((-0.25, 0.2), (0.28, 0.2), (-0.3, -0.18), (0.22, -0.2)):
                c.circle((x + 2.45 + a, 5.35 + b), 0.075, fill=OILY, color=None)
        tube(c, x + 0.35, 1.15, k == 1)
        lens(c, x + 2.45, 1.95)
        if k == 1:
            loose(c, x + 2.45, 1.95, 3)
        else:
            folded(c, x + 2.45, 1.95, 0.2, 100 * k)
    c.segment((0.3, 3.75), (13.15, 3.75), color="light", width=0.8)
    c.text((xs[2] + 1.3, 4.0), STRUT + "white, and it stays white", color="mutedtext")
    c.text((xs[2] + 1.3, 0.4), STRUT + "clear, and it works again", color="mutedtext")
