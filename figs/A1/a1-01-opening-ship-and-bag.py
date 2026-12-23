"""A1, Chapter 1, fig:qst-opening. From the ship to the flask: 25,000 t, 25 t, 5 kg and 50 g."""

import numpy as np
from _a1_01 import EDGE, GRAIN, STRUT, page, places, sack

from chb.figlib import FULL, figure

COLOURS = "real"
GRAMS = (25_000e6, 25e6, 5e3, 50)
STEPS = [round(a / b) for a, b in zip(GRAMS, GRAMS[1:], strict=False)]
assert STEPS == [1000, 5000, 100] and round(GRAMS[0] / GRAMS[-1]) == 500_000_000


@figure("a1-01-opening-ship-and-bag", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Four things from left to right. A cargo ship full of yellow maize, 25,000 tonnes. A truck, 25 tonnes. A bag, 5 kilograms. A small heap "
            "of meal on a dish, 50 grams. Between them stand the factors 1,000, 5,000 and 100.")
def opening(c):
    page(c, FULL, 2.1)
    sea = 1.75
    c.polygon([(0, 1.45), (5.35, 1.45), (5.35, sea)] + [(x, sea + 0.05 * np.sin(5 * x)) for x in np.linspace(5.35, 0, 60)], fill="#CFE3F1", color=None)
    heap = [(0.95, 3.0)] + [(x, 3.0 + 0.55 * np.sin(np.pi * (x - 0.95) / 2.9) ** 0.7) for x in np.linspace(1.0, 3.8, 40)] + [(3.85, 3.0)]
    c.polygon(heap, fill=GRAIN, color=EDGE, width=0.8)
    c.polygon([(0.15, 3.0), (5.15, 3.0), (4.7, 1.5), (0.6, 1.5)], fill="#9F2D2D", color="#4A1414", width=1.1)
    c.segment((0.3, 2.5), (5.0, 2.5), color="white", width=1.0)
    c.polygon([(4.05, 3.0), (4.95, 3.0), (4.95, 4.4), (4.05, 4.4)], fill="#F3F4F6", color="#374151", width=1.0)
    for k in range(3):
        c.polygon([(4.16 + 0.25 * k, 3.85), (4.34 + 0.25 * k, 3.85), (4.34 + 0.25 * k, 4.12), (4.16 + 0.25 * k, 4.12)], fill="#7BA7C7", color=None)
    c.polygon([(4.35, 4.4), (4.75, 4.4), (4.75, 5.0), (4.35, 5.0)], fill="#9F2D2D", color="#4A1414", width=0.9)
    # the truck
    x, y = 6.1, 1.55
    c.polygon([(x, y + 0.3), (x + 1.75, y + 0.3), (x + 1.85, y + 1.15), (x - 0.08, y + 1.15)], fill="#5B7A99", color="#1F2F40", width=1.0)
    c.polygon([(x, y + 1.15)] + [(x + a, y + 1.15 + 0.32 * np.sin(np.pi * a / 1.77)) for a in np.linspace(0, 1.77, 30)], fill=GRAIN, color=EDGE, width=0.8)
    c.polygon([(x + 1.95, y + 0.3), (x + 2.6, y + 0.3), (x + 2.6, y + 0.85), (x + 2.4, y + 1.35), (x + 1.95, y + 1.35)], fill="#D97B29", color="#6B3410", width=1.0)
    c.polygon([(x + 2.08, y + 0.85), (x + 2.5, y + 0.85), (x + 2.34, y + 1.22), (x + 2.08, y + 1.22)], fill="#CFE3F1", color=None)
    for d in (0.35, 0.8, 2.25):
        c.circle((x + d, y + 0.2), 0.2, n=24, fill="#374151", color="#111827", width=0.8)
        c.circle((x + d, y + 0.2), 0.08, n=16, fill="#D1D5DB", color=None)
    sack(c, 10.15, 1.5, 1.25, 1.55)
    for a, b in places(16, lambda u, v: abs(u - 10.15) < 0.36, (9.7, 3.02, 10.6, 3.2), 0.085, 4):
        c.circle((a, b), 0.055, n=12, fill=GRAIN, color=EDGE, width=0.4)
    s = np.linspace(0, 2 * np.pi, 60)
    c.polygon([(12.45 + 0.75 * np.cos(t), 1.75 + 0.22 * np.sin(t)) for t in s], fill="#F8FAFC", color="#374151", width=0.9)
    c.polygon([(12.0, 1.77)] + [(12.45 + a, 1.77 + 0.38 * np.exp(-(a / 0.2) ** 2)) for a in np.linspace(-0.45, 0.45, 40)] + [(12.9, 1.77)], fill="#EBD48E", color=EDGE, width=0.7)
    at = (2.65, 7.4, 10.15, 12.45)
    for x, name, mass in zip(at, ("the ship", "a truck", "the bag", "into the flask"), ("25,000 t", "25 t", "5 kg", "50 g"), strict=True):
        c.text((x, 0.72), STRUT + mass)
        c.text((x, 0.24), STRUT + name, color="mutedtext")
    for a, b, k in zip((4.0, 8.05, 10.75), (6.7, 9.55, 11.85), STEPS, strict=True):
        c.arrow((a, 0.72), (b, 0.72), color="muted", width=0.8)
        c.text(((a + b) / 2, 0.76), f"$1/{k:,}$".replace(",", "{,}"), pos="above", color="mutedtext")
