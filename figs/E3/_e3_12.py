"""Shared by the figures of E3, Chapter 12: atoms of carbon that stay or leave, cells of bacteria, yeast and mould, casein balls with their
coat, the model of the pH in setting milk, and the numbers of the data set alcohol-in-dishes."""

import csv
import math

import numpy as np
from _e3_09 import (
    BACK,
    FAT_LIGHT,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    MARK,
    PROTEIN,
    SUGAR,
    WATER,
    H,
    W,
    atom,
    bent,
    chip,
    cross,
    dashed,
    dot,
    draw,
    drop,
    figure,
    graph,
    hexagon,
    hook,
    ion,
    lines,
    molecules,
    page,
    panel,
    smooth,
    tint,
    words,
)
from _e3_plot import jar

ACID, ALCOHOL, CELL, SOY = "#7C3AED", "#0F6868", "#4D7C0F", "#5B2E12"        # lactic and acetic acid, ethanol, a living cell, soy sauce
CURD, BEER, DOUGH = "#FBF3E4", "#F3C14B", "#F1DDB4"
PKA_LACTIC = 3.86


# ------------------------------------------------------------------------------------------------- the numbers
def ph_at(t):
    """The pH of the milk after t hours. A smooth curve that we drew through three published points."""
    return 4.2 + 2.2 * (1 - np.exp(-np.exp(-(np.asarray(t, float) - 2.72) / 1.37)))


def unsplit(ph, pka=PKA_LACTIC):
    """The share of a weak acid that still has its hydrogen."""
    return 1 / (1 + 10 ** (np.asarray(ph, float) - pka))


def retained():
    """The rows of the table: the way, the hours and the share of the alcohol that is left."""
    with open("data/E3/alcohol-in-dishes/extract/retained.csv", newline="", encoding="utf-8") as f:
        return [(r["way"], float(r["hours"]) if r["hours"] else None, float(r["retained_percent"])) for r in csv.DictReader(f)]


# ------------------------------------------------------------------------------------------------- small things
def carbon(c, x, y, gone=False, r=0.13):
    """A carbon atom: a black dot stays in the liquid, a ring leaves as gas."""
    c.circle((x, y), r, fill="white" if gone else INK, color=INK, width=1.3, layer=MARK)


def row(c, x, y, n, gone=False, step=0.36, r=0.13):
    """n carbon atoms side by side, with their middle at (x, y), and a thin line behind those that hang together."""
    x0 = x - step * (n - 1) / 2
    if n > 1:
        c.segment((x0, y), (x0 + step * (n - 1), y), color=INK, width=1.1, layer=FILL)
    for k in range(n):
        carbon(c, x0 + step * k, y, gone, r)


def gas(c, x, y, r=0.13):
    """A bubble or a molecule of carbon dioxide as a ring."""
    c.circle((x, y), r, fill="white", color=GREY, width=1.2, layer=MARK)


def ball(c, x, y, color, r=0.11):
    c.circle((x, y), r, fill=color, color=color, width=0.8, layer=MARK)


def rod(c, x, y, long=0.6, thick=0.2, turn=0.0, color=CELL, k=0.6):
    """A bacterium in the form of a rod."""
    a, r, s = math.radians(turn), thick / 2, (long - thick) / 2
    pts = [(s + r * math.cos(t), r * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 9)]
    pts += [(-s + r * math.cos(t), r * math.sin(t)) for t in np.linspace(math.pi / 2, 3 * math.pi / 2, 9)]
    c.polygon([(x + p * math.cos(a) - q * math.sin(a), y + p * math.sin(a) + q * math.cos(a)) for p, q in pts], fill=tint(color, k), color=color, width=1.1)


def cocci(c, x, y, n=4, r=0.12, turn=0.0, color=CELL):
    """Round bacteria in a row."""
    a = math.radians(turn)
    for k in range(n):
        d = 1.9 * r * (k - (n - 1) / 2)
        c.circle((x + d * math.cos(a), y + d * math.sin(a)), r, fill=tint(color, 0.6), color=color, width=1.1)


def yeast(c, x, y, r=0.5, bud=True):
    """A cell of yeast, with a bud on its shoulder."""
    if bud:
        c.circle((x + 0.95 * r, y + 0.72 * r), 0.42 * r, fill=tint(CELL, 0.75), color=CELL, width=1.3)
    c.circle((x, y), r, fill=tint(CELL, 0.8), color=CELL, width=1.5)
    c.circle((x - 0.25 * r, y - 0.1 * r), 0.26 * r, fill=tint(CELL, 0.55), color=CELL, width=0.8)


def scissors(c, x, y, r=0.24, turn=180.0, color=PROTEIN):
    """An enzyme as a round body with a mouth. turn is the direction of the mouth."""
    pts = [(x + r * math.cos(math.radians(a + turn)), y + r * math.sin(math.radians(a + turn))) for a in range(35, 326, 10)]
    c.polygon([(x, y), *pts], fill=tint(color, 0.65), color=color, width=1.2, layer=MARK)


def casein(c, x, y, r=0.42, coat="long", minus=True):
    """A ball of casein. Its coat is long with minus charges, or flat, or cut off."""
    c.circle((x, y), r, fill=tint(PROTEIN, 0.75), color=PROTEIN, width=1.3)
    if coat == "none":
        return
    for k in range(12):
        a = 2 * math.pi * k / 12 + 0.13
        p = (x + r * math.cos(a), y + r * math.sin(a))
        if coat == "long":
            q = (x + (r + 0.2) * math.cos(a + 0.1), y + (r + 0.2) * math.sin(a + 0.1))
            c.path([p, (x + (r + 0.1) * math.cos(a - 0.1), y + (r + 0.1) * math.sin(a - 0.1)), q], color=PROTEIN, width=1.1)
            if minus and k % 3 == 0:
                c.text((x + (r + 0.36) * math.cos(a + 0.1), y + (r + 0.36) * math.sin(a + 0.1)), "$-$", pos="center", gap=0, color=WATER)
        else:
            q = (x + (r + 0.05) * math.cos(a + 0.42), y + (r + 0.05) * math.sin(a + 0.42))
            c.path([p, q], color=PROTEIN, width=1.6)


def arrow(c, p, q, color=GREY, width=1.8):
    c.path([p, q], color=color, width=width, arrow="->")


def wedge(c, x, y, w=2.4, h=1.3, holes=False, color="#F2C94C"):
    """A piece of cheese, seen from the side."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + 0.45 * h)], fill=tint(color, 0.35), color=INK, width=1.3)
    if holes:
        for dx, dy, r in ((-0.62, 0.36, 0.16), (0.05, 0.5, 0.26), (0.72, 0.42, 0.2), (0.66, 0.98, 0.14)):
            c.circle((x + dx, y + dy), r, fill="white", color=INK, width=1.0)


__all__ = [
    "ACID",
    "ALCOHOL",
    "BACK",
    "BEER",
    "CELL",
    "CURD",
    "DOUGH",
    "FAT_LIGHT",
    "FILL",
    "FINE",
    "FULL",
    "GREY",
    "INK",
    "MARK",
    "PKA_LACTIC",
    "PROTEIN",
    "SOY",
    "SUGAR",
    "WATER",
    "H",
    "W",
    "arrow",
    "atom",
    "ball",
    "bent",
    "carbon",
    "casein",
    "chip",
    "cocci",
    "cross",
    "dashed",
    "dot",
    "draw",
    "drop",
    "figure",
    "gas",
    "graph",
    "hexagon",
    "hook",
    "ion",
    "jar",
    "lines",
    "math",
    "molecules",
    "np",
    "page",
    "panel",
    "ph_at",
    "retained",
    "rod",
    "row",
    "scissors",
    "smooth",
    "tint",
    "unsplit",
    "wedge",
    "words",
    "yeast",
]
