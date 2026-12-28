"""B3, Chapter 2, fig:dhm-opening. Twenty pairs in 1 and in 0.01 mol/L of salt. The temperatures are computed with the law of the chapter; the ions are not to scale."""

import math

import numpy as np
from _b3 import DNA, EDGE, WATER, WRONG, note, page, tint
from _b3_01 import helix, wave, words
from _b3_02 import ION, TWENTY, melts
from chb.figlib import FULL, figure

T0, T1, LOW, HIGH = 40, 80, 1.35, 5.75


def ions(c, x0, x1, y0, y1, pairs, seed, taken):
    rng, done = np.random.default_rng(seed), []
    while len(done) < 2 * pairs:
        p = (rng.uniform(x0, x1), rng.uniform(y0, y1))
        if any(a - 0.2 < p[0] < b + 0.2 and u - 0.17 < p[1] < v + 0.17 for a, b, u, v in taken) or any(math.dist(p, q) < 0.34 for q in done):
            continue
        plus = len(done) % 2 == 0
        c.circle(p, 0.12, fill=tint(ION if plus else EDGE, 0.75), color=ION if plus else EDGE, width=0.7)
        c.segment((p[0] - 0.06, p[1]), (p[0] + 0.06, p[1]), color=ION if plus else EDGE, width=0.9)
        if plus:
            c.segment((p[0], p[1] - 0.06), (p[0], p[1] + 0.06), color=ION, width=0.9)
        done.append(p)


@figure("b3-02-opening-water-and-brine", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Two glasses with the same helices, half of them closed and half of them parted. The left glass is full of plus and minus ions, and an arrow leads from it to 73 degrees on a thermometer between the glasses. The right glass has two ions, and its arrow leads to 49 degrees.")
def water_and_brine(c):
    page(c, FULL, 2.95)
    for x0, salt, name, pairs, seed in ((0.3, 1, "much salt, 1 mol/L", 26, 4), (8.75, 0.01, "little salt, 0.01 mol/L", 1, 11)):
        x1 = x0 + 4.4
        c.polygon([(x0, 1.0), (x1, 1.0), (x1, 5.9), (x0, 5.9)], fill=tint(WATER, 0.5), color=None)
        c.segment((x0, 5.9), (x1, 5.9), color="#7FB0D3", width=1.0)
        c.path([(x0 - 0.08, 6.7), (x0, 6.6), (x0, 1.0), (x1, 1.0), (x1, 6.6), (x1 + 0.08, 6.7)], color=EDGE, width=1.4)
        taken = []
        for x, y, whole in ((0.35, 5.2, True), (2.35, 4.3, True), (0.5, 3.0, False), (2.4, 1.95, False)):
            if whole:
                helix(c, x0 + x, y, 1.6, turns=1.9)
                taken.append((x0 + x, x0 + x + 1.6, y - 0.2, y + 0.2))
            else:
                for k, ink in enumerate((DNA, tint(DNA, 0.35))):
                    c.path(wave(x0 + x, y - 0.55 * k, 1.6, 0.13, 1.3 + 0.4 * k, 2.0 * k), color=ink, width=1.6)
                taken.append((x0 + x, x0 + x + 1.6, y - 0.7, y + 0.15))
        ions(c, x0 + 0.2, x1 - 0.2, 1.2, 5.7, pairs, seed, taken)
        words(c, (x0 + x1) / 2, 0.55, name)
        t = melts(*TWENTY, salt)
        y = LOW + (HIGH - LOW) * (t - T0) / (T1 - T0)
        left = x0 < 5
        c.arrow((x1 + 0.2, y) if left else (x0 - 0.2, y), (6.42, y) if left else (7.03, y), color=WRONG, width=1.3)
        words(c, 5.6 if left else 7.85, y + 0.3, f"{t:.0f} °C", colour=WRONG)
    c.rounded_rect(6.58, LOW - 0.1, 6.87, HIGH + 0.35, 0.14, fill="white", color=EDGE, width=1.1)
    c.circle((6.725, LOW - 0.25), 0.24, fill=WRONG, color=EDGE, width=1.1)
    c.polygon([(6.67, LOW - 0.2), (6.78, LOW - 0.2), (6.78, HIGH - 0.785), (6.67, HIGH - 0.785)], fill=WRONG, color=None)
    for t in range(T0, T1 + 1, 10):
        y = LOW + (HIGH - LOW) * (t - T0) / (T1 - T0)
        c.segment((6.87, y), (6.98, y), color=EDGE, width=0.8)
        if t in (40, 60, 80):
            words(c, 7.05, y, f"{t}", "right", "mutedtext")
    words(c, 6.72, 6.85, "half are open at")
    note(c, 13.3, 7.15, "ions not to scale")
