"""I2, The kit and the rules, fig:i2-safety-page. The eight rules of the home labs in eight small pictures."""

import math

from _i2_05 import glass
from chb.figlib import FULL, figure, tint

COLOURS = "real"
RED, EDGE, SKIN, CLOTH, WATER = "#B3261E", "#5A6470", "#F1D3B8", tint("#5B8DB8", 0.6), "#7DD3E8"
WORDS = (("read the page", "to its end first"), ("the adult cuts", "the wire"), ("glasses on, from", "first to last"), ("the label before", "the colour"),
         ("nothing goes", "into a mouth"), ("water and power", "stay apart"), ("the packages", "stay closed"), ("count the small", "things"))


def no(c, x, y, r=0.95):
    u = r * math.cos(math.pi / 4)
    c.circle((x, y), r, color=RED, width=1.8)
    c.segment((x - u, y + u), (x + u, y - u), color=RED, width=1.8)


def phone(c, x, y):
    c.rounded_rect(x - 0.3, y - 0.55, x + 0.3, y + 0.55, 0.08, fill="#374151", color=EDGE, width=1.0)
    c.rounded_rect(x - 0.23, y - 0.42, x + 0.23, y + 0.42, 0.03, fill="#E5EEF5", color=None)


@figure("i2-00-safety-page", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Eight small pictures. A page with a hook at its end. A large hand tool on a wire. Safety glasses. A glass of clear water with a label. A spoon, crossed out. A glass and a phone, and a cable that is crossed out. "
            "A closed bag with a small packet in it. Three toothpicks and three balls with the numbers 1 to 3.")
def eight(c):
    c.view(0, 2.54 * FULL, 0, 2.54 * 2.75)
    at = [(1.68 + 3.365 * (i % 4), 4.35 - 3.45 * (i // 4)) for i in range(8)]
    for (x, y), (a, b) in zip(at, WORDS, strict=True):
        c.text((x, y - 0.05), r"\strut " + a, size="small", gap=0)
        c.text((x, y - 0.46), r"\strut " + b, size="small", gap=0)
    mid = [(x, y + 1.35) for x, y in at]

    x, y = mid[0]
    c.polygon([(x - 0.7, y - 0.95), (x + 0.7, y - 0.95), (x + 0.7, y + 0.95), (x - 0.7, y + 0.95)], fill="white", color=EDGE, width=1.3)
    for k in range(6):
        c.segment((x - 0.5, y + 0.7 - 0.24 * k), (x + (0.5 if k % 3 else 0.25), y + 0.7 - 0.24 * k), color=EDGE, width=0.9)
    c.path([(x + 0.1, y - 0.67), (x + 0.25, y - 0.82), (x + 0.55, y - 0.48)], color="#15803D", width=2.0)

    x, y = mid[1]
    c.segment((x - 1.25, y + 0.55), (x - 0.05, y + 0.55), color="#B45309", width=2.2)
    c.segment((x + 0.12, y + 0.55), (x + 1.25, y + 0.55), color="#B45309", width=2.2)
    for s in (-1, 1):
        c.polygon([(x + 0.03 + s * 0.04, y + 0.88), (x + 0.03 + s * 0.27, y + 0.62), (x + 0.03 + s * 0.12, y + 0.1), (x + 0.03, y + 0.1)], fill="#94A3B8", color=EDGE, width=1.0)
        c.path([(x + 0.03 - s * 0.06, y + 0.18), (x + 0.03 + s * 0.42, y - 0.4), (x + 0.03 + s * 0.38, y - 0.95)], color="#1D4ED8", width=4.0)
    c.circle((x + 0.03, y + 0.16), 0.1, n=20, fill="white", color=EDGE, width=1.0)

    x, y = mid[2]
    for s in (-1, 1):
        c.rounded_rect(x + s * 0.6 - 0.48, y - 0.38, x + s * 0.6 + 0.48, y + 0.37, 0.24, fill=tint("#5B8DB8", 0.85), color=EDGE, width=1.5)
        c.path([(x + s * 1.08, y + 0.12), (x + s * 1.38, y + 0.27)], color=EDGE, width=1.5)
    c.segment((x - 0.12, y + 0.05), (x + 0.12, y + 0.05), color=EDGE, width=1.5)

    x, y = mid[3]
    glass(c, x, y - 0.95, "#EAF6FB", 1.9, 1.9, 0.8)
    c.rounded_rect(x - 0.68, y - 0.62, x + 0.68, y + 0.22, 0.05, fill="white", color=EDGE, width=1.0)
    c.text((x, y + 0.01), r"\strut \textbf{LAB}", size="small", gap=0)
    c.text((x, y - 0.38), r"\strut do not drink", size="tiny", gap=0)

    x, y = mid[4]
    c.polygon([(x - 0.52 + 0.27 * math.cos(math.radians(a)), y + 0.36 * math.sin(math.radians(a))) for a in range(0, 360, 12)], fill="white", color=EDGE, width=1.3)
    c.path([(x - 0.25, y), (x + 0.8, y)], color=EDGE, width=2.6)
    no(c, x, y)

    x, y = mid[5]
    glass(c, x - 0.8, y - 0.6, WATER, 0.9, 1.2, 0.75)
    phone(c, x + 0.35, y)
    c.path([(x + 0.35, y - 0.55), (x + 0.4, y - 0.85), (x + 0.7, y - 0.9), (x + 1.05, y - 0.62), (x + 1.05, y - 0.05)], color=EDGE, width=1.6)
    c.rounded_rect(x + 0.88, y - 0.05, x + 1.22, y + 0.35, 0.06, fill="white", color=EDGE, width=1.2)
    for s in (-0.08, 0.08):
        c.segment((x + 1.05 + s, y + 0.35), (x + 1.05 + s, y + 0.52), color=EDGE, width=1.4)
    c.segment((x + 0.72, y + 0.32), (x + 1.38, y - 0.78), color=RED, width=2.2)
    c.segment((x + 0.72, y - 0.78), (x + 1.38, y + 0.32), color=RED, width=2.2)

    x, y = mid[6]
    c.rounded_rect(x - 0.95, y - 0.95, x + 0.95, y + 0.8, 0.08, fill="#EEF4F8", color=EDGE, width=1.3)
    c.segment((x - 0.95, y + 0.55), (x + 0.95, y + 0.55), color="#1D4ED8", width=2.4)
    c.rounded_rect(x - 0.5, y - 0.65, x + 0.5, y + 0.2, 0.06, fill="white", color=EDGE, width=1.2)
    for dy in (-0.05, -0.22, -0.39):
        c.segment((x - 0.32, y + dy), (x + 0.32, y + dy), color=EDGE, width=0.8)

    x, y = mid[7]
    for k in range(3):
        u = x - 0.8 + 0.8 * k
        c.segment((u - 0.14, y - 0.05), (u + 0.14, y + 0.85), color="#C08A4A", width=2.4)
        c.circle((u, y - 0.4), 0.2, n=30, fill="#D9A066", color=EDGE, width=1.0)
        c.text((u, y - 0.86), str(k + 1), size="small", gap=0)
