"""Shared by the figures of P5 Chapter 7: the place of a changed line, the two sides of the lamp, the comb of a turning stick
in Raman light, the numbers of the plate of 1929, and small drawings of clouds and of carbon dioxide.

A shift is the wavenumber of the lamp minus that of the light that comes out. On a page the side of more energy, where the
light gained a step, stands on the left.
"""

import csv
import math
from pathlib import Path

from _p5 import GREY, SHAKE, STRUT, TURN, atom, tint

HCK = 1.438777                           # hc/k in cm K
VIOLET, BLUE, GREEN = 404.66, 435.83, 532.0
N2, O2, CO = 2330.0, 1556.0, 2143.0
B_N2, B_O2 = 1.9896, 1.4377              # the lowest state, huberherzberg2026
MINUS = "$-$"
DATA = Path(__file__).resolve().parents[2] / "data" / "P5" / "rasetti-1929" / "extract"


def place(nm):
    """The wavenumber of a wavelength."""
    return 1e7 / nm


def comes_out(nm, step):
    """The wavelength of the light that lost the step (a negative step is a gain)."""
    return 1e7 / (1e7 / nm - step)


def sides(nm, step, T, power=4):
    """The gain side over the loss side."""
    n = 1e7 / nm
    return ((n + step) / (n - step)) ** power * math.exp(-HCK * step / T)


def pair(nm, step, T):
    """(loss, gain) of one step for all molecules of a sample, against the loss side of a cold one with a small step."""
    n, x = 1e7 / nm, math.exp(-HCK * step / T)
    return (1 - step / n) ** 4 / (1 - x), (1 + step / n) ** 4 * x / (1 - x)


def comb(b, even, odd, T=298.0, nm=253.65, top=44):
    """The turning lines of a stick on both sides of the lamp: (J of the lower level, shift, strength), loss side first. even
    and odd are the weights of the nuclei. The largest line has the strength 1."""
    n0, out = 1e7 / nm, []
    for j in range(top):
        w = (even, odd)[j % 2] * (j + 1) * (j + 2) / (2 * j + 3)
        shift = 4 * b * (j + 1.5)
        out.append((j, shift, w * math.exp(-HCK * b * j * (j + 1) / T) * (1 - shift / n0) ** 4))
        out.append((j, -shift, w * math.exp(-HCK * b * (j + 2) * (j + 3) / T) * (1 + shift / n0) ** 4))
    most = max(s for *_, s in out)
    return [(j, x, s / most) for j, x, s in out if s > 0]


def table(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def pairs(gas):
    """The two places of each tooth that is seen on both sides."""
    return [(float(r["left_px"]), float(r["right_px"])) for r in table("teeth.csv") if r["gas"] == gas and r["left_px"] and r["right_px"]]


def scale(gas):
    return next(float(r["cm-1_per_pixel"]) for r in table("scale.csv") if r["gas"] == gas)


def teeth(gas):
    """Half the distance of each pair of teeth, in cm-1."""
    return [(q - p) / 2 * scale(gas) for p, q in pairs(gas)]


def strip(gas, wide):
    """The darkness of the printed plate as (shift, how much darker than its neighbours). The slow change of the grey, a mean
    over `wide` steps of the picture on both sides, is taken off."""
    middle = sum(p + q for p, q in pairs(gas)) / 2 / len(pairs(gas))
    points = [(int(r["px"]), float(r["grey"])) for r in table("darkness.csv") if r["gas"] == gas]
    out = []
    for k, (x, g) in enumerate(points):
        near = [q for _, q in points[max(0, k - wide):k + wide + 1]]
        out.append(((x - middle) * scale(gas), sum(near) / len(near) - g))
    return out


assert round(comes_out(VIOLET, N2), 1) == 446.8 and round(comes_out(BLUE, N2), 1) == 485.1
assert round(comes_out(GREEN, O2), 1) == 580.0 and round(comes_out(GREEN, N2), 1) == 607.3
assert round(sides(488, 100, 298), 2) == 0.64 and round(sides(488, 1388, 298), 4) == 0.0021
assert abs(pair(532, 310, 298)[1] / pair(532, 310, 298)[0] - sides(532, 310, 298)) < 1e-12


# ---------------------------------------------------------------------------------------------- drawings
class Axis:
    """A straight scale from one x on the page to another one. first is the number on the left."""

    def __init__(self, c, left, right, first, last, y):
        self.c, self.left, self.right, self.first, self.last, self.y = c, left, right, first, last, y

    def __call__(self, number):
        return self.left + (self.right - self.left) * (number - self.first) / (self.last - self.first)

    def draw(self, ticks, words="", names=None, at=None, down=0.5):
        c, y = self.c, self.y
        c.segment((self.left, y), (self.right, y), width=0.8)
        for k, t in enumerate(ticks):
            c.segment((self(t), y), (self(t), y - 0.1), width=0.8)
            name = names[k] if names else (f"{t:,}" if t >= 0 else f"{MINUS}{-t}")
            if name:
                c.text((self(t), y - 0.12), STRUT + name, pos="below", size="small", gap=0)
        if words:
            c.text(((self.left + self.right) / 2 if at is None else at, y - down), STRUT + words, pos="below", size="small", gap=0)


def more_energy(c, x, y, long=1.3):
    """The arrow that says on which side the light has more energy, with its words on the right."""
    c.arrow((x + long, y), (x, y), width=0.9)
    c.text((x + long + 0.08, y), STRUT + "more energy", pos="right", size="small", gap=0)


def cloud(c, x, y, long, wide, angle=0.0, colour=TURN, deep=0.8, dash="solid", width=0.9):
    """The cloud of the electrons as an oval with the half axes long and wide."""
    a = math.radians(angle)
    line = [(x + long * math.cos(t) * math.cos(a) - wide * math.sin(t) * math.sin(a), y + long * math.cos(t) * math.sin(a) + wide * math.sin(t) * math.cos(a))
            for t in (math.tau * k / 72 for k in range(72))]
    c.path(line, closed=True, color=colour, width=width, dash=dash, fill=tint(colour, deep))


def dioxide(c, x, y, ways=(0, 0, 0), across=None, size=1.05, move=(0, 0, 0), names=("O", "C", "O"), r=None):
    """Carbon dioxide or another row of three atoms with its middle at (x, y). ways are the arrows along the row, in
    centimetres, across those across it. move shifts the atoms along the row (a longer or a shorter bond)."""
    spots = [(x + (k - 1) * size + move[k], y) for k in range(3)]
    for a, b in zip(spots, spots[1:], strict=False):
        for up in (-0.06, 0.06):
            c.segment((a[0], y + up), (b[0], y + up), color=GREY, width=1.3)
    for k, (p, name) in enumerate(zip(spots, names, strict=True)):
        atom(c, *p, name, r=r)
        rim = r or 0.28
        if across is not None and across[k]:
            s = 1 if across[k] > 0 else -1
            c.arrow((p[0], y + s * (rim + 0.03)), (p[0], y + s * (rim + 0.03) + across[k]), color=SHAKE, width=1.5)
        elif across is None and ways[k]:
            c.arrow((p[0], y + rim + 0.16), (p[0] + ways[k], y + rim + 0.16), color=SHAKE, width=1.5)
    return spots


IN_STEP, AGAINST, BEND = (-0.55, 0, 0.55), (-0.3, 0.52, -0.3), (-0.32, 0.42, -0.32)


__all__ = ["AGAINST", "BEND", "BLUE", "B_N2", "B_O2", "CO", "GREEN", "HCK", "IN_STEP", "MINUS", "N2", "O2", "VIOLET", "Axis", "cloud", "comb", "comes_out",
           "dioxide", "more_energy", "pair", "place", "scale", "sides", "strip", "table", "teeth"]
