"""A1, Chapter 11, fig:cal-lab-setup. The plain cup, five cups with the unknown before white paper, the phone on books, the thin blue with its syringe."""

import numpy as np
from _a1_11 import STRUT, page

from chb.figlib import FULL, figure

COLOURS = "real"
SIGNAL = (0.0, 0.227, 0.321, 0.418, 0.498, 0.606)


def blue(k):
    lo, hi = np.array((0xF4, 0xFA, 0xFF)), np.array((0x2F, 0x86, 0xE0))
    t = 1 - 10 ** (-1.3 * k)
    return "#" + "".join(f"{round(v):02X}" for v in lo + (hi - lo) * t)


def cup(c, x, y, fill, w=1.0, h=1.45, level=0.72):
    t = lambda u: w / 2 * (0.82 + 0.18 * u)
    c.polygon([(x - t(0), y), (x + t(0), y), (x + t(level), y + level * h), (x - t(level), y + level * h)], fill=fill, color="#8FA3B5", width=0.6)
    c.path([(x - t(1), y + h), (x - t(0), y), (x + t(0), y), (x + t(1), y + h)], color="#4B5563", width=1.2)


@figure("a1-11-lab-additions-setup", size=(FULL, 2.55), aspect="auto", kind="apparatus",
        alt="In the middle, before a white sheet, six clear cups in a row: W0 with plain water and the cups 0 to 4, each a deeper blue than the one before. At the right a jug with the thin blue solution and a syringe "
            "without a needle. At the left a phone stands on a stack of three books at the height of the liquid.")
def setup(c):
    page(c, FULL, 2.55)
    y = 1.15
    c.segment((0.1, y), (13.35, y), color="ink", width=1.2)
    c.polygon([(3.0, y + 0.02), (10.1, y + 0.02), (10.1, 4.9), (3.0, 4.9)], fill="#FFFFFF", color="muted", width=0.9)
    c.text((6.55, 5.25), STRUT + "white paper, in front of a window", color="mutedtext")
    for k, a in enumerate(SIGNAL):
        x = 3.65 + 1.16 * k
        cup(c, x, y + 0.04, blue(a))
        c.text((x, 0.75), "W0" if k == 0 else str(k - 1))
    c.text((3.65, 0.22), STRUT + "water", color="mutedtext")
    c.brace((9.95, 0.52), (4.35, 0.52), color="muted")
    c.text((7.15, 0.0), STRUT + "unknown, with 0 to 4 mL", color="mutedtext")
    for j, (ink, w) in enumerate((("#9B6B43", 2.3), ("#5E7F6B", 2.1), ("#7A6A9B", 1.9))):
        c.polygon([(1.3 - w / 2, y + 0.03 + 0.3 * j), (1.3 + w / 2, y + 0.03 + 0.3 * j), (1.3 + w / 2, y + 0.29 + 0.3 * j), (1.3 - w / 2, y + 0.29 + 0.3 * j)], fill=ink, color="#374151", width=0.7)
    c.rounded_rect(1.12, y + 0.95, 1.32, y + 2.6, 0.06, fill="#374151", color="#111827", width=0.8)
    c.polygon([(1.32, y + 1.75), (1.42, y + 1.75), (1.42, y + 2.0), (1.32, y + 2.0)], fill="#93C5FD", color="#111827", width=0.6)
    c.arrow((1.6, y + 1.87), (2.85, y + 1.87), color="muted", width=1.0, dash="dashed")
    c.text((1.25, y + 2.98), STRUT + "phone", color="mutedtext")
    c.text((1.3, 0.75), STRUT + "books", color="mutedtext")
    # the jug with the thin blue, and the syringe
    c.polygon([(10.85, y + 0.04), (12.35, y + 0.04), (12.4, y + 1.1), (10.8, y + 1.1)], fill="#2F86E0", color="#1E5AA8", width=0.7)
    c.path([(10.6, y + 1.95), (10.78, y + 1.7), (10.85, y + 0.04), (12.35, y + 0.04), (12.45, y + 1.95)], color="#4B5563", width=1.4)
    c.path([(12.43, y + 1.5), (12.95, y + 1.4), (12.95, y + 0.6), (12.38, y + 0.5)], color="#4B5563", width=1.8, smooth=True)
    c.text((11.65, 0.75), STRUT + "thin blue", color="mutedtext")
    c.polygon([(11.42, y + 2.35), (11.88, y + 2.35), (11.88, y + 3.85), (11.42, y + 3.85)], fill="#FFFFFF", color="#4B5563", width=1.1)
    c.polygon([(11.44, y + 2.37), (11.86, y + 2.37), (11.86, y + 3.05), (11.44, y + 3.05)], fill="#2F86E0", color=None)
    c.polygon([(11.44, y + 3.05), (11.86, y + 3.05), (11.86, y + 3.17), (11.44, y + 3.17)], fill="#374151", color=None)
    c.segment((11.65, y + 3.17), (11.65, y + 4.35), color="#4B5563", width=2.0)
    c.segment((11.4, y + 4.35), (11.9, y + 4.35), color="#4B5563", width=2.4)
    c.segment((11.65, y + 2.35), (11.65, y + 2.08), color="#4B5563", width=2.6)
    for j in range(6):
        c.segment((11.42, y + 2.5 + 0.24 * j), (11.55, y + 2.5 + 0.24 * j), color="#4B5563", width=0.7)
    c.text((12.05, y + 3.2), STRUT + "syringe", pos="right", color="mutedtext")
