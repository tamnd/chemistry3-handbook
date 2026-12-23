"""Shared by the figures of P3, Chapter 1: the things on the kitchen table, two baths, and the numbers of the chapter.

The canvas is in centimetres (_p3.page).
"""

import csv
import math
import os
import random

from _p3 import GREY, STRUT, tint

STEEL, WOOD, PAPER, SKIN, ICE = "#64748B", "#B7791F", "#A8A29E", "#D9A07A", "#7DB4D8"
WARM, COLD = "#BE123C", "#1D4ED8"          # the warmer and the colder side
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
PRESSURES = "data/P3/gas-thermometer/extract/pressures.csv"

# Touch factors in J/(m2 s^1/2 K): steel from its three properties, a finger and soft pine from bhattacharjee2020.
BETA_STEEL, BETA_FINGER, BETA_PINE, SKIN_T, ROOM = 7175.0, 1450.0, 331.0, 32.0, 20.0


def touch(beta, thing=ROOM, skin=SKIN_T):
    """The temperature of the place where a finger touches a thick thing, by eq:zer-touch."""
    return (BETA_FINGER * skin + beta * thing) / (BETA_FINGER + beta)


def flow(beta, seconds, thing=ROOM, skin=SKIN_T):
    """The heat that leaves the skin, in W for each cm2."""
    b = BETA_FINGER * beta / (BETA_FINGER + beta)
    return b * (skin - thing) / math.sqrt(math.pi * seconds) / 10000


assert round(touch(BETA_STEEL), 1) == 22.0 and round(touch(BETA_PINE), 1) == 29.8
assert round(flow(BETA_STEEL, 1), 2) == 0.82 and round(flow(BETA_PINE, 1), 2) == 0.18

# The four states of the example with two ways: 1 mol of an ideal gas of single atoms. Energies in J.
GAS_R = 8.314462618
V1, V2, T1, T2 = 10.0, 20.0, 300.0, 360.0


def bar(litres, kelvin):
    """The pressure of 1 mol of an ideal gas in bar."""
    return 0.08314462618 * kelvin / litres


HEATING = 1.5 * GAS_R * (T2 - T1)
WORK_1, WORK_2 = -GAS_R * T2 * math.log(V2 / V1), -GAS_R * T1 * math.log(V2 / V1)
assert (round(HEATING), round(WORK_1), round(WORK_2)) == (748, -2075, -1729)


def spoon(c, x, y, length, colour, turn=0.0, k=0.45):
    """A spoon from above: the bowl at (x, y) and the handle of the given length to the right, turned by `turn` degrees."""
    a = math.radians(turn)

    def at(u, v):
        return x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)

    w, h = 0.17 * length, 0.115 * length
    pts = [(0.7 * w, 0.028 * length), (0.97 * length, 0.045 * length), (length, 0.03 * length), (length, -0.03 * length), (0.97 * length, -0.045 * length), (0.7 * w, -0.028 * length)]
    c.polygon([at(*q) for q in pts], fill=tint(colour, k), color=colour, width=0.8)
    ring = [at(w * math.cos(t), h * math.sin(t)) for t in [2 * math.pi * i / 60 for i in range(60)]]
    c.polygon(ring, fill=tint(colour, k), color=colour, width=0.8)
    c.polygon([at(0.72 * w * math.cos(t) - 0.02 * length, 0.68 * h * math.sin(t)) for t in [2 * math.pi * i / 60 for i in range(60)]],
              fill=tint(colour, k + 0.2), color=None)


def slab(c, x, y, w, h, colour, k=0.55, grain=False):
    """A body from the side with its lower left corner at (x, y). grain=True draws the lines of wood."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=tint(colour, k), color=colour, width=0.9)
    if grain:
        for i, part in enumerate((0.3, 0.68)):
            c.path([(x + w * t / 20, y + h * part + 0.035 * math.sin(1.3 * t + 2 * i)) for t in range(1, 20)], color=colour, width=0.4)


def display(c, x, y, value, probe=None, w=1.7, h=0.62):
    """A thermometer with a display with its middle at (x, y), and a probe to the point `probe`."""
    if probe:
        c.path([(x - w / 2 + 0.1, y), probe] if probe[0] < x else [(x + w / 2 - 0.1, y), probe], color="muted", width=2.0)
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.1, color="ink", width=0.9, fill="white")
    c.text((x, y), STRUT + value)


def finger(c, x, y, length=1.9, w=0.8, down=True):
    """A finger from the side that points down (or up) with its tip at (x, y)."""
    s = 1 if down else -1
    r = w / 2
    pts = [(x - r, y + s * length), (x - r, y + s * r)]
    pts += [(x + r * math.cos(t), y + s * (r + r * math.sin(t))) for t in [math.pi + math.pi * i / 24 for i in range(25)]]
    pts += [(x + r, y + s * length)]
    c.path(pts, color="#8A5A3C", width=0.9, fill=tint(SKIN, 0.45))
    c.path([(x + 0.55 * r, y + s * 0.25 * w), (x + 0.98 * r, y + s * 0.42 * w), (x + 0.98 * r, y + s * 0.95 * w), (x + 0.6 * r, y + s * 0.95 * w)],
           color="#8A5A3C", width=0.6, fill="white", closed=True)


def shaking(c, box, nx, ny, r, colour, length, seed=1, k=0.3):
    """Atoms in rows in the box (x0, y0, x1, y1), each with a mark of the given length for its motion."""
    x0, y0, x1, y1 = box
    rng = random.Random(seed)
    for i in range(nx):
        for j in range(ny):
            x, y = x0 + (i + 0.5) * (x1 - x0) / nx, y0 + (j + 0.5) * (y1 - y0) / ny
            a = rng.uniform(0, math.pi)
            u = (math.cos(a) * length / 2, math.sin(a) * length / 2)
            c.segment((x - u[0], y - u[1]), (x + u[0], y + u[1]), color=colour, width=0.9)
            c.circle((x, y), r, fill=tint(colour, k), color=colour, width=0.6)


def cup(c, x, y, w, h, liquid=None, level=0.75, handle=True, colour="ink"):
    """A cup from the side with the middle of its floor at (x, y). Gives the height of the liquid."""
    top, foot = w / 2, 0.36 * w
    z = y + level * h
    if liquid:
        a = foot + (top - foot) * level
        c.polygon([(x - foot, y + 0.04), (x + foot, y + 0.04), (x + a, z), (x - a, z)], fill=tint(liquid, 0.6), color=None)
        c.segment((x - a, z), (x + a, z), color=liquid, width=0.8)
    c.path([(x - top, y + h), (x - foot, y), (x + foot, y), (x + top, y + h)], color=colour, width=1.3)
    if handle:
        c.path([(x + 0.93 * top, y + 0.8 * h), (x + top + 0.32 * h, y + 0.74 * h), (x + top + 0.3 * h, y + 0.42 * h), (x + 0.84 * top, y + 0.32 * h)],
               color=colour, width=1.3, smooth=True)
    return z


def rows(path):
    """The rows of a CSV file as maps from the name of a column to a number, or to the word that stands there."""
    def value(s):
        try:
            return float(s)
        except ValueError:
            return s
    with open(os.path.join(ROOT, path), newline="", encoding="utf-8") as fh:
        return [{k: value(v) for k, v in r.items()} for r in csv.DictReader(fh)]


def ratios(bath="p_373_bar"):
    """The ratios p/p3 of the twelve bulbs, by gas: a list of (density, ratio)."""
    out = {}
    for r in rows(PRESSURES):
        out.setdefault(r["gas"], []).append((r["density_mol_L"], r[bath] / r["p_273_bar"]))
    return out


__all__ = ["BETA_PINE", "BETA_STEEL", "COLD", "GAS_R", "GREY", "HEATING", "ICE", "PAPER", "ROOM", "SKIN", "SKIN_T", "STEEL", "T1", "T2", "V1", "V2", "WARM",
           "WOOD", "WORK_1", "WORK_2", "bar", "cup", "display", "finger", "flow", "ratios", "rows", "shaking", "slab", "spoon", "touch"]
