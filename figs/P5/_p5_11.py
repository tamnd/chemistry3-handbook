"""Shared by the figures of P5, Chapter 11: the lines of the ions, the simple sum, the valleys, and an axis with numbers.

The numbers are read from data/P5/nitrogen-ion, so no figure types them again.
"""

import csv
import math
from pathlib import Path

from _p5 import GREY, LOST, STRUT, tint

DATA = Path(__file__).resolve().parents[2] / "data" / "P5" / "nitrogen-ion" / "extract"
PHOTON = 21.22                              # the photon of the helium lamp in eV
PRICES = {"X": 15.581, "A": 16.699, "B": 18.751}
MASS = 7.0015                               # the reduced mass of nitrogen in u
PER_EV = 8065.544


def rows(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


STATES = {(r["species"], r["state"]): {k: float(v) for k, v in r.items() if k not in ("species", "state")} for r in rows("states.csv")}


def place(species, state, v, first=None):
    """The place of the line with v steps, in eV. first is the place of the first line of the band."""
    s = STATES[species, state]
    if first is None:
        first = next(float(r["place_eV"]) for r in rows("lines.csv") if (r["ion"], r["state"], r["v"]) == (species, state, "0"))
    return first + (s["we_per_cm"] * v - s["wexe_per_cm"] * v * (v + 1)) / PER_EV


def mean_steps(mass, wavenumber, d):
    """The mean number of steps for two equal springs with their floors d picometres apart."""
    return mass * wavenumber * d * d / 674305


def share(mean, v):
    return math.exp(-mean) * mean**v / math.factorial(v)


def nitrogen_steps(state):
    a, b = STATES["N2", "X"], STATES["N2+", state]
    return mean_steps(MASS, (a["we_per_cm"] + b["we_per_cm"]) / 2, a["re_pm"] - b["re_pm"])


def band(state, last=6, least=0.004):
    """The lines of one band of nitrogen as (place, share), with the share of the tallest one as 1."""
    m = nitrogen_steps(state)
    s = [share(m, v) for v in range(last + 1)]
    top = max(s)
    return [(place("N2+", state, v), h / top) for v, h in enumerate(s) if h / top > least]


def valley(species, state, mass=MASS):
    """The curve of Morse for the measured constants: the energy in eV above the floor at the length r in pm."""
    s = STATES[species, state]
    we, x, re = s["we_per_cm"], s["wexe_per_cm"], s["re_pm"]
    depth, a = we * we / (4 * x) / PER_EV, math.sqrt(x * mass / 16.857629) / 100
    return lambda r: depth * (1 - math.exp(-a * (r - re)))**2


def level(species, state, v):
    s = STATES[species, state]
    return (s["we_per_cm"] * (v + 0.5) - s["wexe_per_cm"] * (v + 0.5)**2) / PER_EV


class Axis:
    """An axis from the value a at x0 to the value b at x1, at the height y of the page. axis(value) is the place."""

    def __init__(self, c, x0, x1, y, a, b, ticks, digits=0, words="", numbers="below", arrow=True, gap=0.0):
        self.x0, self.x1, self.a, self.b, self.y = x0, x1, a, b, y
        if arrow:
            c.arrow((x0, y), (x1 + 0.3, y), width=1.0)
        else:
            c.segment((x0, y), (x1, y), width=1.0)
        for t in ticks:
            d = -0.1 if numbers == "below" else 0.1
            c.segment((self(t), y), (self(t), y + d), width=0.8)
            c.text((self(t), y + d), f"{t:.{digits}f}", pos=numbers, size="small", gap=2)
        if words:
            c.text(((x0 + x1) / 2, y + (-0.72 - gap if numbers == "below" else 0.72 + gap)), STRUT + words)

    def __call__(self, v):
        return self.x0 + (self.x1 - self.x0) * (v - self.a) / (self.b - self.a)


def bars(c, axis, lines, height, colour=LOST, width=1.8, base=None):
    """The lines (place, share) of a spectrum on an axis."""
    y = axis.y if base is None else base
    for x, h in lines:
        c.segment((axis(x), y), (axis(x), y + height * h), color=colour, width=width)


def oval(x, y, a, b, turn=0.0, n=48):
    t0 = math.radians(turn)
    pts = [(x + a * math.cos(t) * math.cos(t0) - b * math.sin(t) * math.sin(t0),
            y + a * math.cos(t) * math.sin(t0) + b * math.sin(t) * math.cos(t0)) for t in [math.tau * k / n for k in range(n)]]
    return [*pts, pts[0]]


def lobe(x, y, length, width, turn, n=48):
    """The outline of one half of a cloud: a drop with its point at (x, y)."""
    t0, pts = math.radians(turn), []
    for k in range(n + 1):
        t = math.tau * k / n
        u, w = length * (1 - math.cos(t)) / 2, width * math.sin(t) * (1 - math.cos(t)) / 2.6
        pts.append((x + u * math.cos(t0) - w * math.sin(t0), y + u * math.sin(t0) + w * math.cos(t0)))
    return pts


def panel(c, x0, y0, x1, y1, words, colour=GREY):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=colour, width=0.8, fill="white")
    if words:
        c.text(((x0 + x1) / 2, y1 + 0.28), STRUT + words)


def pair(c, x, y, size=0.34, colour="ink", gone=False):
    """The two electrons of a level as two arrows. gone leaves the second one out."""
    c.arrow((x - 0.09, y - size), (x - 0.09, y + size), color=colour, width=1.1)
    if not gone:
        c.arrow((x + 0.09, y + size), (x + 0.09, y - size), color=colour, width=1.1)


__all__ = ["DATA", "MASS", "PHOTON", "PRICES", "STATES", "Axis", "band", "bars", "level", "lobe", "mean_steps", "nitrogen_steps", "oval", "pair",
           "panel", "place", "rows", "share", "tint", "valley"]
