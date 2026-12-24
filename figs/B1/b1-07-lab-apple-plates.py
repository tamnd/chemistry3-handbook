"""B1, Chapter 7, fig:enz-lab-plates. The five plates of the lab from above, before the hour begins. Drawn, and not a result."""

import math

from _b1 import STRUT, page, tint
from chb.figlib import FULL, figure

SKIN, FLESH, OILFILM, VINEGAR = "#B91C1C", "#FBF3D9", "#EAB308", "#D6C08A"
PLATES = (("A", "plain", "nothing"), ("B", "vinegar", "the right pH"), ("C", "salt", "not clear"), ("D", "oil", "some oxygen"), ("E", "warm water", "the fold?"))


def slice_(x, y, k=1.0):
    """A slice of an apple from above: a half moon."""
    out = [(x + k * 0.72 * math.cos(math.radians(a)), y - 0.18 + k * 0.72 * math.sin(math.radians(a))) for a in range(0, 181, 6)]
    return out, out + [(x + k * 0.72 * math.cos(math.radians(a)), y - 0.18 - k * 0.2 * math.sin(math.radians(a))) for a in range(180, -1, -12)]


@figure("b1-07-lab-apple-plates", size=(FULL, 1.95), kind="drawing",
        alt="Five round white plates in a row with the letters A to E, each with one pale slice of apple. A, plain, takes nothing away. B lies in vinegar, which "
            "takes away the right pH. C has grains of salt on it, and what it takes away is not clear. D has a film of oil, which takes away some of the "
            "oxygen. E was in warm water, which perhaps takes away the fold.")
def draw(c):
    page(c, FULL, 1.95)
    for k, (name, what, takes) in enumerate(PLATES):
        x, y = 1.36 + 2.68 * k, 2.95
        c.circle((x, y), 1.2, n=80, fill="white", color="#9CA3AF", width=1.0)
        c.circle((x, y), 0.92, n=80, fill="#F9FAFB", color="#D1D5DB", width=0.7)
        if name == "B":
            c.circle((x, y - 0.02), 0.86, n=60, fill=tint(VINEGAR, 0.55), color=None)
        skin, whole = slice_(x, y)
        c.polygon(whole, fill=FLESH, color="#D6C08A", width=0.7)
        c.path(skin, color=SKIN, width=2.2)
        if name == "C":
            for i in range(26):
                a, r = 2.399963 * i, 0.085 * math.sqrt(i + 0.5)
                c.polygon([(x + 1.25 * r * math.cos(a) + s, y + 0.06 + 0.75 * r * math.sin(a) + t) for s, t in ((-0.03, -0.03), (0.03, -0.03), (0.03, 0.03), (-0.03, 0.03))],
                          fill="white", color="#6B7280", width=0.4)
        if name == "D":
            c.polygon(slice_(x, y - 0.0, 1.12)[1], fill=OILFILM, color=OILFILM, width=0.6, opacity=0.35)
        c.text((x, 4.55), STRUT + name)
        c.text((x, 1.25), STRUT + what)
        c.text((x, 0.68), STRUT + takes, color="mutedtext")
