"""Chapter 4 of M3: the curves of the class, the soft solids, Griffith's fibres, and the drawing of a flat bar."""

import importlib.util
import math
from functools import lru_cache
from pathlib import Path

from _m3 import METAL, PULL, arrow, rect

from chb.figlib import MAIN, tint

DATA = Path(__file__).resolve().parents[2] / "data" / "M3"
NAMES = {"steel-1018": "steel 1018", "steel-4130": "steel 4130", "brass": "brass", "copper": "copper", "aluminium": "aluminium"}
TINTS = {"steel-1018": "#374151", "steel-4130": "#1F2937", "brass": "#A16207", "copper": "#B45309", "aluminium": "#6B7280"}
GLASS_E, GLASS_K = 70e3, 0.75                            # MPa and MPa m^1/2, chosen inside the ranges of the encyclopedia


@lru_cache
def program(name):
    """The program fetch.py of a data folder."""
    spec = importlib.util.spec_from_file_location("fetch_" + name.replace("-", "_"), DATA / name / "fetch.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


@lru_cache
def bars():
    """{name of the bar: [(strain, stress in MPa)]} of the eleven bars of the class."""
    return {k: v[1] for k, v in program("tensile-class-bars").curves().items()}


@lru_cache
def numbers(name):
    """The four numbers of a bar, evaluated from its curve, with the slopes in GPa."""
    return program("tensile-class-bars").evaluate(bars()[name])


@lru_cache
def cards():
    """{name of the bar: (elongation of the marks as a share, class modulus in GPa, area after over area before)}."""
    out = {}
    for name, (row, _) in program("tensile-class-bars").curves().items():
        row = {k: float(v) for k, v in row.items() if k != "bar"}
        out[name] = (row["marks_after_mm"] / 50 - 1, row["class_modulus_mpa"] / 1000, row["area_after_mm2"] / row["width_mm"] / row["thickness_mm"])
    return out


def kind(name):
    return name.rsplit("-", 1)[0]


def thin(pts, step, end=None):
    """The readings with at least the distance step in strain between them, up to the strain end."""
    out = [pts[0]]
    for p in pts[1:]:
        if end is not None and p[0] > end:
            break
        if abs(p[0] - out[-1][0]) >= step:
            out.append(p)
    return out


def flat_bar(c, x, y0, y1, w, colour=METAL, neck=None, gap=0.0, share=0.55):
    """A flat bar on end, from y0 to y1, with the width w. neck is (height, width left over); gap parts the halves there."""
    fill = tint(colour, share)
    if neck is None:
        rect(c, x - w / 2, y0, x + w / 2, y1, colour=colour, width=1.0, fill=fill, layer=MAIN)
        return
    h, left = neck
    n, s = 14, 0.9 * w
    halves = []
    for sign, end in ((-1, y0), (1, y1)):
        side = [(w / 2 - (w / 2 - left / 2) * math.exp(-((i / n * 2.4) ** 2)), h + sign * (gap / 2 + s * i / n * 1.6)) for i in range(n + 1)]
        side = [p for p in side if (p[1] - end) * sign < 0] + [(w / 2, end)]
        halves.append(side)
    if gap:
        for side in halves:
            c.path([(x + a, b) for a, b in side] + [(x - a, b) for a, b in reversed(side)], closed=True, color=colour, width=1.0, fill=fill, layer=MAIN)
    else:
        side = [*reversed(halves[0]), *halves[1][1:]]
        c.path([(x + a, b) for a, b in side] + [(x - a, b) for a, b in reversed(side)], closed=True, color=colour, width=1.0, fill=fill, layer=MAIN)


def pulls(c, x, y0, y1, size=0.5, colour=PULL, width=2.2):
    """Two arrows that pull at the ends of an upright bar."""
    arrow(c, x, y1, x, y1 + size, colour=colour, width=width)
    arrow(c, x, y0, x, y0 - size, colour=colour, width=width)
