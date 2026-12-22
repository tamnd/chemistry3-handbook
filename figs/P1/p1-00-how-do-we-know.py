"""P1, preface, fig:p1-how-do-we-know. Six facts about matter, each with the experiment that gave it."""

import math
import random

from _p1_00 import GLASS, WATER_BLUE

from chb.figlib import BACK, FULL, figure, tint

COLOURS = "real"
FACTS = [("Matter comes in grains", "a speck in water never rests", 1),
         ("One mole is 6 with 23 zeros", "a battery, a tube and a clock", 2),
         ("The atom has a tiny heavy core", "a few particles come back", 4),
         ("Its energies go in steps", "hydrogen has four lines", 5),
         ("An electron spreads out", "single dots make stripes", 6),
         ("Oxygen has two single electrons", "the liquid hangs on a magnet", 12)]
LINES = [(410.2, "#6A3FA0"), (434.0, "#4B4FC0"), (486.1, "#1C8AA8"), (656.3, "#C0281C")]      # nm, in air: Chapter 5
W, H = 5.0, 4.6


@figure("p1-00-how-do-we-know", size=(FULL, 3.6), kind="drawing",
        alt="Six small pictures, each with a fact and its experiment. A jagged track of a speck in water: matter comes in grains. A "
            "battery with a tube over one wire in a bowl: the number in one mole. Straight arrows through a foil and one that comes "
            "back: the atom has a small heavy core. Four bright lines on black: energies go in steps. Dots in stripes: an electron "
            "spreads out. A bent thread between two poles: oxygen has two single electrons.")
def know(c):
    rnd = random.Random(1909)
    for i, (fact, test, chapter) in enumerate(FACTS):
        x0, y0 = W * (i % 3), -H * (i // 3)
        x, y = x0 + W / 2, y0
        c.polygon([(x0 + 0.35, y - 2.35), (x0 + W - 0.35, y - 2.35), (x0 + W - 0.35, y), (x0 + 0.35, y)],
                  fill="#101418" if i == 3 else tint(WATER_BLUE, 0.93), color=None, layer=BACK)
        c.text((x, y - 2.72), fact, color="accent", size="small", gap=0)
        c.text((x, y - 3.14), test, size="small", gap=0)
        c.text((x, y - 3.56), f"Chapter {chapter}", size="small", color="muted", gap=0)
        if i == 0:
            pts, p = [], [x0 + 1.2, y - 1.5]
            while len(pts) < 26:
                pts.append(tuple(p))
                q = [p[0] + rnd.gauss(0.07, 0.5), p[1] + rnd.gauss(0.03, 0.42)]
                if x0 + 0.7 < q[0] < x0 + W - 0.7 and y - 2.1 < q[1] < y - 0.35:
                    p = q
            c.path(pts, color=GLASS, width=0.7)
            c.circle(pts[-1], 0.16, fill="#C9862B", color="ink", width=0.6)
        elif i == 1:
            c.path([(x - 1.5, y - 1.0), (x - 1.5, y - 2.1), (x + 0.6, y - 2.1), (x + 0.6, y - 1.0)], color=GLASS, width=1.2)
            c.polygon([(x - 1.48, y - 2.08), (x + 0.58, y - 2.08), (x + 0.58, y - 1.25), (x - 1.48, y - 1.25)],
                      fill=tint(WATER_BLUE, 0.7), color=None)
            c.path([(x - 1.15, y - 1.75), (x - 1.15, y - 0.25), (x - 0.65, y - 0.25), (x - 0.65, y - 1.75)], color=GLASS, width=1.0,
                   fill="white")
            c.polygon([(x - 1.13, y - 1.73), (x - 0.67, y - 1.73), (x - 0.67, y - 0.75), (x - 1.13, y - 0.75)],
                      fill=tint(WATER_BLUE, 0.7), color=None)
            for bx, by in ((-0.98, -1.5), (-0.82, -1.25), (-0.95, -0.98)):
                c.circle((x + bx, y + by), 0.06, fill="white", color=GLASS, width=0.5)
            c.rounded_rect(x + 1.05, y - 1.75, x + 1.65, y - 0.8, 0.05, fill="white", color=GLASS, width=1.1)
            c.text((x + 1.35, y - 1.3), "9 V", size="small", gap=0)
            c.path([(x + 1.2, y - 0.8), (x + 1.2, y - 0.5), (x + 0.2, y - 0.5), (x + 0.2, y - 1.8)], color="ink", width=0.8)
            c.path([(x + 1.35, y - 1.75), (x + 1.35, y - 2.22), (x - 0.9, y - 2.22), (x - 0.9, y - 1.6)], color="ink", width=0.8)
        elif i == 2:
            c.polygon([(x + 0.35, y - 2.1), (x + 0.47, y - 2.1), (x + 0.47, y - 0.25), (x + 0.35, y - 0.25)], fill="#D8A81E", color=None)
            for k, dy in enumerate((-0.45, -0.8, -1.55, -1.9)):
                c.arrow((x - 1.8, y + dy), (x + 1.8, y + dy + (0.05, 0, -0.12, 0)[k]), color=GLASS, width=0.8)
            c.segment((x - 1.8, y - 1.18), (x + 0.4, y - 1.18), color="accent", width=1.2)
            c.arrow((x + 0.4, y - 1.18), (x - 1.5, y - 1.42), color="accent", width=1.2)
        elif i == 3:
            for nm, colour in LINES:
                u = x0 + 0.7 + (nm - 390) / 290 * (W - 1.4)
                c.segment((u, y - 2.1), (u, y - 0.25), color=colour, width=2.2)
        elif i == 4:
            n = 0
            while n < 420:
                u, v = rnd.uniform(-1, 1), rnd.uniform(-0.95, 0.95)
                if rnd.random() < math.cos(2.5 * math.pi * u) ** 2 * math.exp(-1.6 * u * u):
                    c.point((x + 1.85 * u, y - 1.17 + v), color="ink", r=0.6)
                    n += 1
        else:
            for s in (-1, 1):
                c.polygon([(x + s * 0.55, y - 1.0), (x + s * 1.1, y - 0.75), (x + s * 1.9, y - 0.75), (x + s * 1.9, y - 1.75),
                           (x + s * 1.1, y - 1.75), (x + s * 0.55, y - 1.5)], fill=tint(GLASS, 0.6), color=GLASS, width=0.9)
            c.path([(x - 0.35, y - 0.15), (x + 0.25, y - 0.15), (x + 0.05, y - 0.4), (x - 0.15, y - 0.4)], closed=True, color=GLASS,
                   fill="white", width=0.9)
            c.path([(x - 0.05, y - 0.4), (x - 0.02, y - 0.75), (x + 0.12, y - 1.02), (x + 0.5, y - 1.2)], color="#3B7DD8", width=2.0)
    c.view(0, 3 * W, -2 * H + 0.75, 0.05)
