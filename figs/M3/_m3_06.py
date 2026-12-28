"""Shared by the figures of M3, Chapter 6: the numbers of the text, a clear lamp, and the two bands across a junction.

The drawing tools (page, say, rungs, dot, rainbow, visible) are those of M2, Chapter 8. Energies are in eV, wavelengths in nm.

    lamp(c, 2.0, 3.0, 1.2, visible(467))           a clear cap with two wires and a glowing chip
    bands(c, 1.0, 5.0, 2.0, 1.6, 0.8)              two bands from x = 1.0 to 5.0, 1.6 apart, that rise by 0.8 to the right
    strip(c, f, 0, 1)                              the strip of visible light on a frame whose x is an energy in eV
"""

import csv
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve()
sys.path.append(str(HERE.parents[1] / "M2"))

from _m2_08 import (
    ANTI,
    ATOM,
    BACK,
    BAND,
    BOND,
    CELL,
    COPPER,
    ELECTRON,
    EMPTY,
    FILL,
    FULL,
    FULLC,
    GAP,
    HOLE,
    MAIN,
    MARK,
    SECOND,
    axis,
    card,
    dot,
    figure,
    note,
    page,
    pl,
    rainbow,
    rungs,
    say,
    tint,
    visible,
)

HC = 1239.842                                                          # eV nm
KB = 8.617333e-5                                                       # eV/K
VT = KB * 300                                                          # V
Q, EPS0, EPS_SI = 1.602177e-19, 8.854188e-12, 11.7
N_SI, OWN = 4.99e22, 1.0e10                                            # per cm3
GAN, INN, BEND = 3.42, 0.70, 1.43                                      # eV (talwar2025)
CRYSTAL, PLASTIC, GLOW, METAL = "#D9E2EC", "#F3F6F8", "#FDE68A", "#9CA3AF"
RED = "#D7261E"                                                        # the light of 623 nm as the eye names it, on a screen
N_SIDE, P_SIDE = tint(ELECTRON, 0.88), tint(HOLE, 0.88)                # the two sides of a junction
MINUS_SIGN = "\N{MINUS SIGN}"


def table(name):
    with open(HERE.parents[2] / "data" / "M3" / name / "extract" / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


DIODES = [(r["colour"], int(r["wavelength_nm"]), float(r["first_glow_V"])) for r in table("diode-colours")]


def ev(nm):
    return HC / nm


def mix(x, bend=BEND):
    """The gap of indium gallium nitride with the share x of indium, a model."""
    return (1 - x) * GAN + x * INN - bend * x * (1 - x)


def step(donors, acceptors, own=OWN):
    """The voltage across a junction in balance at 300 K."""
    return VT * math.log(donors * acceptors / own**2)


def width(n, more=0.0):
    """The width of the empty zone in nm for n foreign atoms in 1 cm3 on both sides, with a backward voltage more."""
    return 1e9 * math.sqrt(4 * EPS_SI * EPS0 * (step(n, n) + more) / (Q * n * 1e6))


assert [round(ev(nm), 2) for _, nm, _ in DIODES] == [1.99, 2.12, 2.19, 2.65]
assert round(step(1e17, 1e17), 2) == 0.83 and round(width(1e17)) == 147 and round(width(1e17, 5)) == 388
assert round(ev(mix(0.15))) == 438 and round(ev(mix(0.25))) == 502 and round(mix(0.198), 2) == 2.65


def lamp(c, x, y, size, ink, glow=True, cap=PLASTIC, legs=1.0):
    """A diode from the side. (x, y) is the middle of the flat bottom of the cap, size is the width of the cap."""
    s = size / 2
    dome = [(x + s * 0.86 * math.cos(t), y + 1.15 * size * 0.62 + s * 0.86 * math.sin(t)) for t in np.linspace(0, math.pi, 40)]
    for d in (-0.4, 0.4):
        c.segment((x + d * s, y + 0.55 * s), (x + d * s, y - legs), color=METAL, width=2.2, layer=BACK)
    c.polygon([(x - s, y), (x + s, y), (x + s, y + 0.22 * s), (x + 0.86 * s, y + 0.22 * s), *dome, (x - 0.86 * s, y + 0.22 * s), (x - s, y + 0.22 * s)],
              color=ATOM, width=0.9, fill=cap, layer=FILL)
    c.polygon([(x - 0.62 * s, y + 0.5 * s), (x - 0.18 * s, y + 0.5 * s), (x - 0.1 * s, y + 0.86 * s), (x - 0.7 * s, y + 0.86 * s)], color=ATOM, width=0.6, fill=METAL,
              layer=MARK)
    c.polygon([(x + 0.18 * s, y + 0.5 * s), (x + 0.62 * s, y + 0.5 * s), (x + 0.5 * s, y + 0.95 * s), (x + 0.25 * s, y + 0.95 * s)], color=ATOM, width=0.6, fill=METAL,
              layer=MARK)
    p = (x - 0.4 * s, y + 0.93 * s)
    c.path([p, (x - 0.1 * s, y + 1.22 * s), (x + 0.36 * s, y + 0.95 * s)], color=ATOM, width=0.6, layer=MARK)
    if glow:
        for r, t in ((0.44, 0.72), (0.3, 0.45), (0.18, 0.1)):
            c.circle(p, r * s, color=None, fill=tint(ink, t), layer=MARK)
    c.polygon([(p[0] - 0.09 * s, p[1] - 0.07 * s), (p[0] + 0.09 * s, p[1] - 0.07 * s), (p[0] + 0.09 * s, p[1] + 0.07 * s), (p[0] - 0.09 * s, p[1] + 0.07 * s)],
              color=ATOM, width=0.5, fill=ink if glow else ATOM, layer=MARK)
    return p


def bend(x, mid, half):
    """0 on the left of a zone, 1 on the right, two parabolas in it."""
    t = np.clip((np.asarray(x, dtype=float) - mid) / half, -1, 1)
    return np.where(t < 0, 0.5 * (1 + t) ** 2, 1 - 0.5 * (1 - t) ** 2)


def bands(c, x0, x1, y, gap, up, half=0.7, depth=0.7):
    """The edges of the two bands across a junction, with the n-type side on the left. Gives the lower edge of the upper band as a function."""
    mid = (x0 + x1) / 2
    xs = np.linspace(x0, x1, 161)
    low = y + up * bend(xs, mid, max(half, 0.02))
    for e, d, ink in ((low, -depth, "#C7CDD6"), (low + gap, depth, "#EEF1F5")):
        c.polygon([*zip(xs, e, strict=True), *zip(xs[::-1], (e + d)[::-1], strict=True)], color=None, fill=ink, layer=BACK)
        c.path(list(zip(xs, e, strict=True)), color=FULLC, width=1.6, layer=MAIN)

    def edge(x):
        return float(y + gap + up * bend(x, mid, max(half, 0.02)))

    return edge


def strip(c, f, y0, y1, a=390, b=750, step=3):
    """The strip of visible light on a frame f whose x is an energy in eV."""
    for nm in range(a, b, step):
        ink = visible(nm + step / 2)
        p, q = f(ev(nm + step), 0)[0], f(ev(nm), 0)[0]
        c.polygon([(p - 0.01, y0), (q, y0), (q, y1), (p - 0.01, y1)], color=None, fill=ink, layer=BACK)


def wave(c, p, q, ink, n=4, size=0.12, head=0.22, width=1.4):
    """A photon: a wavy arrow from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    size_all = math.hypot(*d)
    u = d / size_all
    v = np.array([-u[1], u[0]])
    ts = np.linspace(0, size_all - head, 24 * n)
    pts = [tuple(p + t * u + size * math.sin(2 * math.pi * n * t / (size_all - head)) * v) for t in ts]
    c.path(pts, color=ink, width=width, layer=MARK)
    c.path([pts[-1], tuple(q)], color=ink, width=width, arrow="->", layer=MARK)


def ion(c, x, y, sign, r=0.17):
    """A foreign atom that cannot move: a square with a plus or a minus."""
    ink = ANTI if sign > 0 else ELECTRON
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], color=ATOM, width=0.7, fill="white", layer=FILL)
    c.segment((x - 0.6 * r, y), (x + 0.6 * r, y), color=ink, width=1.3, layer=MARK)
    if sign > 0:
        c.segment((x, y - 0.6 * r), (x, y + 0.6 * r), color=ink, width=1.3, layer=MARK)


def bar(c, x0, x1, y0, y1, mid=None, names=True):
    """A crystal seen from the side, n-type on the left and p-type on the right."""
    mid = (x0 + x1) / 2 if mid is None else mid
    c.polygon([(x0, y0), (mid, y0), (mid, y1), (x0, y1)], color=None, fill=N_SIDE, layer=BACK)
    c.polygon([(mid, y0), (x1, y0), (x1, y1), (mid, y1)], color=None, fill=P_SIDE, layer=BACK)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=ATOM, width=0.9, fill=None, layer=MAIN)
    if names:
        say(c, (x0 + mid) / 2, y1 + 0.28, "n-type")
        say(c, (x1 + mid) / 2, y1 + 0.28, "p-type")


__all__ = [
    "ANTI",
    "ATOM",
    "BACK",
    "BAND",
    "BEND",
    "BOND",
    "CELL",
    "COPPER",
    "CRYSTAL",
    "DIODES",
    "ELECTRON",
    "EMPTY",
    "EPS0",
    "EPS_SI",
    "FILL",
    "FULL",
    "FULLC",
    "GAN",
    "GAP",
    "GLOW",
    "HC",
    "HOLE",
    "INN",
    "KB",
    "MAIN",
    "MARK",
    "METAL",
    "MINUS_SIGN",
    "N_SI",
    "N_SIDE",
    "OWN",
    "PLASTIC",
    "P_SIDE",
    "RED",
    "SECOND",
    "VT",
    "Q",
    "axis",
    "bands",
    "bar",
    "bend",
    "card",
    "dot",
    "ev",
    "figure",
    "ion",
    "lamp",
    "math",
    "mix",
    "note",
    "np",
    "page",
    "pl",
    "rainbow",
    "rungs",
    "say",
    "step",
    "strip",
    "tint",
    "visible",
    "wave",
    "width",
]  # fmt: skip
