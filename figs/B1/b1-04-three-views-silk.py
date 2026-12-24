"""B1, Chapter 4, fig:pep-three-views. Silk: a thread on a reel, chains in a stack of sheets, the formula of six residues."""

import math

import numpy as np
from _b1 import STRUT, page
from _b1_04 import STRAND, paper, ribbon
from chb.figlib import FULL, figure

COLOURS = "real"


def reel(c, x, y):
    """A wooden reel with pale silk and a loose end."""
    for k in (-1, 1):
        c.polygon([(x - 1.0, y + k * 1.15), (x + 1.0, y + k * 1.15), (x + 1.0, y + k * 1.4), (x - 1.0, y + k * 1.4)], fill="#C99A62", color="#7A5530", width=0.9)
    c.polygon([(x - 0.8, y - 1.15), (x + 0.8, y - 1.15), (x + 0.8, y + 1.15), (x - 0.8, y + 1.15)], fill="#F3ECD8", color="#A39770", width=0.9)
    for k in range(1, 23):
        v = y - 1.15 + 2.3 * k / 23
        c.segment((x - 0.8, v - 0.04), (x + 0.8, v + 0.04), color="#C9BE9C", width=0.7)
    c.polygon([(x - 0.35, y - 1.13), (x - 0.12, y - 1.13), (x - 0.12, y + 1.13), (x - 0.35, y + 1.13)], fill="#FFFFFF", color=None, opacity=0.7)
    c.path([(x + 0.8, y - 0.5), (x + 1.2, y - 0.75), (x + 1.35, y - 0.2), (x + 1.75, y - 0.45), (x + 2.0, y - 0.1)], color="#A39770", width=1.8, smooth=True)
    c.path([(x + 0.8, y - 0.5), (x + 1.2, y - 0.75), (x + 1.35, y - 0.2), (x + 1.75, y - 0.45), (x + 2.0, y - 0.1)], color="#F3ECD8", width=1.0, smooth=True)


@figure("b1-04-three-views-silk", size=(FULL, 3.1), kind="three-views",
        alt="Silk in three views. Above left, a wooden reel with pale, shining thread. Above right, three sheets one above the other, each made of four stretched bands that lie side by side; "
            "arrows show that neighbours run in opposite directions. Below, the formula of six residues in a row, with side chains H, CH2-OH, H, CH3, H "
            "and CH3.")
def draw(c):
    page(c, FULL, 3.1)
    reel(c, 2.4, 5.7)
    s, n = 0.19, 7
    turn, tilt = -28, 24
    a, b = math.radians(turn), math.radians(tilt)
    for level in range(3):
        for k in range(4):
            z = 4.8 * (k - 1.5)
            y0 = 6.2 * (level - 1)
            ca = np.array([(3.3 * (i - (n - 1) / 2), y0 + 0.9 * (-1) ** i, z) for i in range(n)])
            if k % 2:
                ca = ca[::-1]
            ribbon(c, ca, [p + [0, 0, 2.0] for p in ca], 9.0, 5.45, turn, tilt, s, wide=2.6, colour=STRAND)
            if level == 2:
                ends = []
                for e in (ca[-1] + [0.8 * (-1 if k % 2 else 1), 0, 0], ca[-1] + [4.6 * (-1 if k % 2 else 1), 0, 0]):
                    u, w = e[0] * math.cos(a) + e[2] * math.sin(a), e[2] * math.cos(a) - e[0] * math.sin(a)
                    ends.append((9.0 + s * u, 5.45 + s * (y0 * math.cos(b) - w * math.sin(b))))
                c.arrow(*ends, color="ink", width=1.4)
    p = paper(c, ["", "Ser", "", "Ala", "", "Ala"], 0.75, 1.35, b=0.78, up=True, side=0.55, ends=False, dots=False, thick=1.5, colour="ink")
    for i in (1, 3, 5):
        x, y = p[i, "A"]
        c.segment((x, y), (x, y - 0.38), color="ink", width=1.0)
        c.label((x, y - 0.55), r"\mathrm{H}", pos="center")
    for i, w in enumerate(["Gly", "Ser", "Gly", "Ala", "Gly", "Ala"], 1):
        c.text((p[i, "A"][0], 0.05 if i % 2 else 3.05), STRUT + w, color="mutedtext")
