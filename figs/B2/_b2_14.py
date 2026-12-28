"""Shared by the figures of B2, Chapter 14: the small map of a body with its states, the big map with streets that are open in one
direction, the glucose of two real days, the three payers of a run, and the numbers of the text.

    mini(c, 0.3, 0.4, 4.0, 3.2, LIVER)              # the small map: the streets of an organ dark, the others pale
    mini(c, 0.3, 0.4, 5.8, 3.4, RUN, lit=True)      # the streets that are open in one hour, in the colours of the volume
    m = big(c, streets=("glycolysis",), one=(("store", 0),))
"""

import csv
import math
from functools import cache
from pathlib import Path

from _b2 import CARBON, ELECTRON, GIBBS, GREY, PHOSPHATE, PROTON, RIGHT, WRONG, atp, cross, hook, page, proton, tint
from _b2_13 import CLOSED, SWEET, bend, blunt, curve, dot, graph, lines, panel, sugar, words
from _b2_map import STREETS, Map, way

from chb.figlib import MARK

DATA = Path(__file__).resolve().parents[2] / "data/B2"
BLOOD, BRAIN, LIVER_INK, MUSCLE_INK, FAT_INK = "#B91C1C", "#7C3AED", "#9A3412", "#BE123C", "#A16207"
INSULIN, DOOR, BUBBLE = "#1D4ED8", "#15803D", "#94A3B8"
ORGANS = {"brain": BRAIN, "liver": LIVER_INK, "muscle": MUSCLE_INK, "fat tissue": FAT_INK, "red cells": BLOOD}

# ------------------------------------------------------------------------------------------ the numbers of the text
MOLAR = 180.156
SPOON = 5 * 5e-3 * MOLAR
assert round(SPOON, 1) == 4.5 and round(SPOON / 5.0 * 60) == 54


def payers(t, a=10.0, b=40.0):
    """The shares of phosphocreatine, of lactate and of oxygen at the time t in seconds."""
    p, o = math.exp(-t / a), 1 - math.exp(-t / b)
    return p, 1 - p - o, o


assert round(payers(1)[0], 2) == 0.90 and round(payers(60)[2], 2) == 0.78 and round(payers(18.5)[1], 2) == 0.47
STORES = {"glucose": 4.5e-3 * 15.6, "glycogen": 0.5 * 17.6, "protein": 170.0, "fat": 12 * 37.0}


@cache
def day(name):
    """The glucose of one day as (minutes after midnight, mmol/L)."""
    with open(DATA / "glucose-days/extract/days.csv", newline="", encoding="utf-8") as f:
        return [(float(r["minute"]), float(r["glucose_mg_per_dl"]) * 10 / MOLAR) for r in csv.DictReader(f) if r["curve"] == name]


# ------------------------------------------------------------------------------------------ the small map
ICONS = {"fire": "citric acid cycle, chain", "fatty": "fatty acids", "ketone": "ketone bodies", "acetyl": "acetyl group"}
NODES = {"glycogen": (0.15, 1, "glycogen"), "glucose": (0.5, 1, "glucose"), "fat": (0.85, 1, "fat"),
         "lactate": (0.15, 0.5, "lactate"), "pyruvate": (0.5, 0.5, "pyruvate"), "fatty": (0.85, 0.5, "fatty acids"),
         "fire": (0.15, 0, "fire, ATP"), "acetyl": (0.5, 0, "acetyl"), "ketone": (0.85, 0, "ketones")}
ROADS = {("glucose", "glycogen"), ("glycogen", "glucose"), ("glucose", "pyruvate"), ("pyruvate", "glucose"), ("pyruvate", "lactate"), ("lactate", "pyruvate"),
         ("pyruvate", "acetyl"), ("acetyl", "fire"), ("fat", "fatty"), ("fatty", "fat"), ("fatty", "acetyl"), ("acetyl", "ketone"), ("ketone", "acetyl")}
BURN = {("glucose", "pyruvate"), ("pyruvate", "acetyl"), ("acetyl", "fire")}
RED = {("glucose", "pyruvate"), ("pyruvate", "lactate")}
BRAIN_MAP = BURN | {("ketone", "acetyl")}
FAT = BURN | {("fat", "fatty"), ("fatty", "fat")}
MUSCLE = BURN | {("glucose", "glycogen"), ("glycogen", "glucose"), ("pyruvate", "lactate"), ("lactate", "pyruvate"), ("fatty", "acetyl"), ("ketone", "acetyl")}
LIVER = ROADS - {("ketone", "acetyl")}
# the four hours: the share of each open street, 1 for wide and 0.5 for thin
MEAL = {("glucose", "glycogen"): 1, ("glucose", "pyruvate"): 1, ("pyruvate", "acetyl"): 1, ("acetyl", "fire"): 1, ("fatty", "fat"): 1}
RUN = {("glycogen", "glucose"): 1, ("glucose", "pyruvate"): 1, ("pyruvate", "lactate"): 1, ("pyruvate", "acetyl"): 1, ("acetyl", "fire"): 1, ("fat", "fatty"): 1,
       ("fatty", "acetyl"): 1}
BRAIN_FIRE = {("glucose", "pyruvate"): 0.1, ("pyruvate", "acetyl"): 0.1}          # the brain burns glucose in each hour
MORNING = BRAIN_FIRE | {("glycogen", "glucose"): 1, ("lactate", "pyruvate"): 0.5, ("pyruvate", "glucose"): 1, ("fat", "fatty"): 1, ("fatty", "acetyl"): 1,
                        ("acetyl", "fire"): 1, ("acetyl", "ketone"): 0.5}
MISSING = BRAIN_FIRE | {("glycogen", "glucose"): 1, ("lactate", "pyruvate"): 0.5, ("pyruvate", "glucose"): 1, ("fat", "fatty"): 1, ("fatty", "acetyl"): 1,
                        ("acetyl", "fire"): 1, ("acetyl", "ketone"): 1}


def icon(c, n, x, y, live=True):
    """The sign of a station of the small map, about 0.7 cm wide."""
    ink, body = ("ink", SWEET) if live else ("#C5CAD1", "white")

    def ball(u, v, r=0.085, fill=CARBON):
        c.circle((x + u, y + v), r, fill=fill if live else "white", color=ink if live else "#C5CAD1", width=0.6)

    def hexagon(u, r, part=6):
        c.polygon([(x + u + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k)) - (0 if part == 6 else 0.4 * r)) for k in range(part)],
                  fill=body, color=ink, width=0.9)

    if n == "glycogen":
        for k in (-1, 0, 1):
            hexagon(0.25 * k, 0.145)
    elif n == "glucose":
        hexagon(0, 0.2)
    elif n in ("pyruvate", "lactate"):
        hexagon(0, 0.22, 4)
        if n == "lactate":
            ball(0.3, 0, 0.055, ELECTRON)
            ball(0.3, 0.17, 0.055, ELECTRON)
    elif n == "fat":
        for k in (-0.13, 0, 0.13):
            c.segment((x - 0.2, y + k), (x + 0.3, y + k), color=ink if live else "#C5CAD1", width=1.3)
        c.segment((x - 0.2, y - 0.17), (x - 0.2, y + 0.17), color=ink if live else "#C5CAD1", width=2.2)
    elif n == "fatty":
        c.path([(x - 0.3 + 0.1 * k, y + (0.06 if k % 2 else -0.06)) for k in range(7)], color=ink if live else "#C5CAD1", width=1.3)
    elif n == "acetyl":
        ball(-0.1, 0)
        ball(0.1, 0)
    elif n == "ketone":
        for k in range(4):
            ball(-0.27 + 0.18 * k, 0)
    elif n == "fire":
        c.polygon([(x + 0.24 * u, y + 0.24 * v) for u, v in ((0, -1), (-0.7, -0.75), (-0.8, 0), (-0.35, 0.45), (-0.25, 0.05), (0.1, 1.1), (0.35, 0.3), (0.65, 0.45), (0.8, -0.3), (0.6, -0.85))],
                  fill="#F97316" if live else "white", color="#C2410C" if live else "#C5CAD1", width=0.9)


def mini(c, x, y, w, h, on, up=(), signs=False, wall=False):
    """The small map in the field (x, y, w, h) between the middles of its outer stations. on is a set of roads, or a dict with their widths;
    up are the stations that rise; signs draws pictures in place of words."""
    wide = on if isinstance(on, dict) else dict.fromkeys(on, 0)

    def box(n):
        u, v, t = NODES[n]
        return x + (u - 0.15) / 0.7 * w, y + v * h, 0.86 if signs else 0.166 * len(t) + 0.2, 0.46

    alive = {n for r in wide for n in r}
    for road in sorted(ROADS, key=lambda r: (r in wide, r)):
        a, b = road
        (xa, ya, wa, _), (xb, yb, wb, _) = box(a), box(b)
        s = 0.1 if (b, a) in ROADS else 0.0
        g = 0.04
        if ya == yb:
            d = 1 if xb > xa else -1
            p, q = (xa + d * (wa / 2 + g), ya + d * s), (xb - d * (wb / 2 + g), yb + d * s)
        elif xa == xb:
            d = 1 if yb > ya else -1
            p, q = (xa - d * s, ya + d * (0.23 + g)), (xb - d * s, yb - d * (0.23 + g))
        else:
            p, q = (xa - wa / 2 + 0.15, ya - 0.23 - g), (xb + 0.3, yb + 0.23 + g)
        if road in wide:
            c.arrow(p, q, color=CARBON, width=1.3 + 1.3 * wide[road])
        else:
            c.arrow(p, q, color="#CDD2D8", width=0.7)
    for n in NODES:
        u, v, a, b = box(n)
        live = n in alive
        if signs:
            icon(c, n, u, v, live)
            continue
        c.rounded_rect(u - a / 2, v - b / 2, u + a / 2, v + b / 2, 0.08, color=CLOSED if n in up else GREY if live else "#CDD2D8", width=1.6 if n in up else 0.8,
                       fill=tint(CLOSED, 0.86) if n in up else "white")
        words(c, u, v, NODES[n][2], "ink" if live else "#8B929C")
    if wall:
        blocked(c, box("glucose")[0] - box("glucose")[2] / 2 - 0.45, y + h)


# ------------------------------------------------------------------------------------------ the big map with open streets
def big(c, streets=(), one=(), thin=(), seen=True, here=None):
    """The map of the volume. streets are open as a whole; one is a list of (street, part) that is open in this direction only; thin the
    same with a thin line. Nobody moves a station."""
    m = Map(c, lit=streets, seen=tuple(s for s in STREETS if s not in streets and STREETS[s][1] != 12) if seen else (), here=here)
    for k, group in enumerate((one, thin)):
        for s, part in group:
            pts = way(STREETS[s][0][part][0], STREETS[s][0][part][-1], STREETS[s][0][part][1:-1])
            ink, width = STREETS[s][2], (2.6, 1.6)[k]
            if len(pts) > 2:
                c.path(pts[:-1], color=ink, width=width)
            c.arrow(pts[-2], pts[-1], color=ink, width=width)
    return m


def blocked(c, x, y, h=0.62):
    """A closed gate across a street that runs from left to right at the height y."""
    c.segment((x, y - h / 2), (x, y + h / 2), color=CLOSED, width=3.0)


def rise(c, x, y, h=0.42):
    """The mark of a thing that rises."""
    c.arrow((x, y - h / 2), (x, y + h / 2), color=CLOSED, width=2.6)


# ------------------------------------------------------------------------------------------ the parts of the sketches
def spoon(c, x, y, s=1.0, full=True):
    """A spoon from the side and above, with sugar in its bowl at (x, y)."""
    oval = [(x + 0.52 * s * math.cos(t), y + 0.3 * s * math.sin(t)) for t in (2 * math.pi * k / 40 for k in range(40))]
    c.path([(x + 0.5 * s, y + 0.03 * s), (x + 1.0 * s, y + 0.16 * s), (x + 1.95 * s, y + 0.3 * s)], color="#64748B", width=max(1.2, 3.4 * s))
    c.polygon(oval, fill="#E2E8F0", color="#64748B", width=0.7 + 0.5 * s)
    if full:
        heap = [(x - 0.4 * s + 0.8 * s * k / 20, y + 0.02 * s + 0.3 * s * math.sin(math.pi * k / 20)) for k in range(21)]
        c.polygon([*heap, *((x + 0.4 * s - 0.8 * s * k / 20, y + 0.02 * s - 0.16 * s * math.sin(math.pi * k / 20)) for k in range(21))], fill="white", color="#94A3B8", width=0.8)


def door(c, x, y, h=0.62, open_=True, colour=DOOR):
    """A door for glucose in a wall that runs up and down at x."""
    for s in (-1, 1):
        c.rounded_rect(x - 0.17, y + s * 0.11 if s > 0 else y - h / 2, x + 0.17, y + h / 2 if s > 0 else y - 0.11, 0.06, fill=tint(colour, 0.35), color=colour, width=1.0)


__all__ = [
    "BLOOD",
    "BRAIN",
    "BRAIN_MAP",
    "BUBBLE",
    "CARBON",
    "CLOSED",
    "DATA",
    "DOOR",
    "ELECTRON",
    "FAT",
    "FAT_INK",
    "GIBBS",
    "GREY",
    "ICONS",
    "INSULIN",
    "LIVER",
    "LIVER_INK",
    "MARK",
    "MEAL",
    "MISSING",
    "MORNING",
    "MUSCLE",
    "MUSCLE_INK",
    "NODES",
    "ORGANS",
    "PHOSPHATE",
    "PROTON",
    "RED",
    "RIGHT",
    "RUN",
    "SPOON",
    "STORES",
    "SWEET",
    "WRONG",
    "atp",
    "bend",
    "big",
    "blocked",
    "blunt",
    "cross",
    "curve",
    "day",
    "door",
    "dot",
    "graph",
    "hook",
    "icon",
    "lines",
    "math",
    "mini",
    "page",
    "panel",
    "payers",
    "proton",
    "rise",
    "spoon",
    "sugar",
    "tint",
    "words",
]
