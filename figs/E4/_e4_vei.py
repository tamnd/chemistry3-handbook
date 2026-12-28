"""Shared by the figures of E4, Chapter 12: the colours of the ores, grains spread without chance, a net of cracks, and the nine types of ore.

    for x, y in spread(48): ...                     48 even places in the unit square, always the same
    NINE                                            name, metal, factor, tonnes and company of the nine types, from data/E4/ore-grades

The numbers come from data/E4/ore-grades and data/E4/crust-and-chondrite. Only the grade of porphyry copper, 0.44 percent, stands here (refs/john2010).
"""

import csv
import math
from pathlib import Path

from _e4_01 import BACK, FILL, GREY, LINE, MARK, rect, tint, words

DATA = Path(__file__).resolve().parents[2] / "data" / "E4"
COPPER, GOLDEN, DARK, RUST = "#A64B12", "#B98A00", "#33373D", "#9A4A1C"
BRINE, HOT, SEA, QUARTZ, GRANITE, STONE = "#2F6FB3", "#C2570C", "#2F6FB3", "#8B93A1", "#B0705A", "#7C7467"
WITH = {"sulfur": "#C2570C", "oxygen": "#2F6FB3", "metal": "#A67C00"}


def _read(folder, name):
    with open(DATA / folder / "extract" / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


CRUST_PPM = {r["symbol"]: float(r["crust_ppm"]) for r in _read("crust-and-chondrite", "crust-and-chondrite.csv") if r["crust_ppm"]}
CRUST_PPM.setdefault("Hg", 0.08)                    # Parker 1967, Table 20, column of Taylor
ORES = _read("ore-grades", "ore-types.csv")
COPPER_YEARS = _read("ore-grades", "copper-reserves.csv")
_WITH = {"Fe": "oxygen", "W": "oxygen", "Sn": "oxygen", "Au": "metal"}
_AS_PRINTED = {"Fe": 508000, "Zn": 28000, "Pb": 21500, "W": 5200, "Sn": 12700, "Hg": 3500, "Cu": 4400}          # the grades of the table in Section 12.1, ppm
_NAME = {"Fe": "iron", "Zn": "zinc", "Pb": "lead", "W": "tungsten", "Sn": "tin", "Hg": "mercury", "Cu": "copper"}


def _nine():
    out = []
    for r in ORES:
        if r["in_the_table"] not in ("yes", "size only"):
            continue
        e = r["metal"]
        ppm = float(_AS_PRINTED.get(e) or round(float(r["metal_ppm"]), 1))
        if e != "Cu" and abs(ppm / float(r["metal_ppm"]) - 1) > 0.015:
            raise ValueError(r)
        name = _NAME.get(e) or ("gold in veins" if "vein" in r["model"] else "gold in limestone")
        out.append((name, e, ppm / CRUST_PPM[e], 10 ** float(r["tonnage_log10_mean"]), _WITH.get(e, "sulfur")))
    return sorted(out, key=lambda t: t[2])


NINE = _nine()


def spread(n, start=0.5):
    """n places in the unit square that fill it evenly, made with two irrational steps."""
    return [((start + 0.7548776662466927 * i) % 1, (start + 0.5698402909980532 * i) % 1) for i in range(1, n + 1)]


def outline(points, colour=LINE, width=1.0):
    return {"closed": True, "color": colour, "width": width, "points": points}


def area(c, points, colour, share=0.5, edge=None, width=0.8, layer=FILL):
    """A filled field with a thin edge in its own colour."""
    c.path(points, closed=True, color=edge or colour, width=width, fill=tint(colour, share), layer=layer)


def dots(c, points, colour, r=0.07, layer=MARK):
    for x, y in points:
        c.circle((x, y), r, fill=colour, color=colour, width=0.3, layer=layer)


def crack(p, q, sway, n=24, turns=1.5, phase=0.4):
    """A line from p to q that bends a little to both sides."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    s = math.hypot(dx, dy)
    return [(p[0] + dx * i / n - dy / s * sway * math.sin(2 * math.pi * turns * i / n + phase) * math.sin(math.pi * i / n),
             p[1] + dy * i / n + dx / s * sway * math.sin(2 * math.pi * turns * i / n + phase) * math.sin(math.pi * i / n)) for i in range(n + 1)]


def key(c, x, y, colour, text, r=0.1, share=0.0, gap=0.25):
    """A dot of a colour and its word."""
    c.circle((x, y), r, fill=tint(colour, share), color=colour, width=0.8, layer=MARK)
    words(c, x + gap, y, text, pos="right", gap=0)


def patch(c, x, y, colour, text, share=0.5):
    """A small field of a colour and its word."""
    rect(c, x - 0.16, y - 0.12, x + 0.16, y + 0.12, colour=colour, width=0.8, fill=tint(colour, share), layer=MARK)
    words(c, x + 0.3, y, text, pos="right", gap=0)


def cut(c, x0, y0, x1, y1, colour=GREY):
    """The frame around a cut."""
    rect(c, x0, y0, x1, y1, colour=colour, width=1.0, layer=MARK)


assert [t[1] for t in NINE] == ["Fe", "Cu", "Zn", "Au", "Pb", "Au", "W", "Sn", "Hg"]
assert abs(NINE[1][2] - 80) < 1e-9 and abs(NINE[8][2] - 43750) < 1e-6
__all__ = ["BACK", "BRINE", "COPPER", "COPPER_YEARS", "CRUST_PPM", "DARK", "GOLDEN", "GRANITE", "HOT", "NINE", "ORES", "QUARTZ", "RUST", "SEA", "STONE", "WITH",
           "area", "crack", "cut", "dots", "key", "patch", "spread"]
