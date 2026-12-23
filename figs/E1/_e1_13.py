"""Shared by the figures of Chapter 13 of E1: one invented cream with 25 ingredients, small drawings, and the interval of a share.

The amounts of the cream are invented. They are there for the arithmetic, and they are no recipe.
"""

import math

from _e1_label import STRUT

from chb.figlib import FILL, tint

FRONT, BACK_SIDE, WARN, OCHRE, PLUM, GREY = "#B45309", "#0F6868", "#BE123C", "#8A6D00", "#86198F", "#6B7280"
CAN, DOES, FEELS = "#1D4ED8", "#0F6868", "#B45309"          # the three columns of the chapter

# The steps over 1 percent of the invented cream, in percent of its mass, and the preservative after them.
STEPS = (("Aqua", 68.0), ("Glycerin", 8.0), ("Caprylic/Capric Triglyceride", 7.0), ("Cetearyl Alcohol", 5.0),
         ("Butyrospermum Parkii Butter", 4.0), ("Glyceryl Stearate", 3.0), ("Panthenol", 1.5))
PRESERVATIVE = ("Phenoxyethanol", 0.8)
NAMES = 25
REST = 100 - sum(p for _, p in STEPS)                        # what the 18 names under the line share
assert abs(REST - 3.5) < 1e-9 and NAMES - len(STEPS) == 18


def quad(c, x0, y0, x1, y1, **kw):
    """An upright rectangle."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, **kw)


def note(c, x, y, lines, side="right", colour="ink", step=0.42):
    """Lines of words with the middle of the first one at (x, y)."""
    for k, t in enumerate([lines] if isinstance(lines, str) else lines):
        c.text((x, y - k * step), STRUT + t, pos=side, gap=0, color=colour)


def molecule(c, x, y, r=0.24, turn=0.0, colour=WARN):
    """One water molecule, from three balls: a coloured oxygen and two white hydrogens, turned by `turn` degrees."""
    for s in (1, -1):
        a = math.radians(turn + s * 52.2)
        c.circle((x + 1.2 * r * math.cos(a), y + 1.2 * r * math.sin(a)), 0.65 * r, color="ink", width=0.6, fill="white", layer=FILL)
    c.circle((x, y), r, color="ink", width=0.6, fill=tint(colour, 0.35), layer=FILL)


def star(c, x, y, r=0.2, full=False, colour=FRONT):
    """A star with five points, empty or full."""
    pts = [(x + (r if k % 2 == 0 else 0.42 * r) * math.sin(math.pi * k / 5), y + (r if k % 2 == 0 else 0.42 * r) * math.cos(math.pi * k / 5))
           for k in range(10)]
    c.path(pts, closed=True, color=colour, width=0.9, fill=colour if full else "white", layer=FILL)


def front(c, x, y, w, h, name, words, colour, kind="tube"):
    """The front of a pack: its name, one large claim in a field, and a plain shape round it."""
    if kind == "bottle":
        quad(c, x + 0.36 * w, y + h, x + 0.64 * w, y + h + 0.45, color=colour, width=0.9, fill=tint(colour, 0.5))
    elif kind == "tube":
        c.path([(x + 0.3 * w, y), (x + 0.7 * w, y), (x + 0.66 * w, y - 0.4), (x + 0.34 * w, y - 0.4)], closed=True, color=colour, width=0.9,
               fill=tint(colour, 0.5))
    c.rounded_rect(x, y, x + w, y + h, 0.05 if kind == "box" else 0.22, color=colour, width=1.1, fill=tint(colour, 0.9), layer=FILL)
    c.text((x + w / 2, y + h - 0.45), STRUT + name, pos="center", color="mutedtext")
    lines = [words] if isinstance(words, str) else words
    mid = y + 0.5 * h
    k = 0.32 * len(lines) + 0.18
    c.rounded_rect(x + 0.12, mid - k, x + w - 0.12, mid + k, 0.12, color=None, fill=colour, layer=FILL)
    for i, t in enumerate(lines):
        c.text((x + w / 2, mid + 0.5 * ((len(lines) - 1) / 2 - i)), STRUT + t, pos="center", gap=0, color="white")
    c.text((x + w / 2, y + 0.28), STRUT + "example", pos="center", color="mutedtext")


def wilson(yes, n, z=1.96):
    """The interval of Wilson for a share, with 95 percent confidence."""
    p, d = yes / n, 1 + z * z / n
    mid, half = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return mid - half, mid + half


__all__ = ["BACK_SIDE", "CAN", "DOES", "FEELS", "FRONT", "GREY", "NAMES", "OCHRE", "PLUM", "PRESERVATIVE", "REST", "STEPS", "WARN", "front",
           "molecule", "note", "quad", "star", "wilson"]
