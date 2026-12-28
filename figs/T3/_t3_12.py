"""Shared by the figures of T3, Chapter 12: a pack with a label, the table of `data/T3/ozone-gases`, the model of a store that leaks, the
twenty substances before two sieves, the 64 bottles of the claim that is built, and the two bisphenols.

All packs, labels and firms are invented. Each number is computed here, and an `assert` compares it with the text.
"""

import csv
import math
from itertools import product
from pathlib import Path

from _t3 import FILL, GREY, MASS, STRUT, WRONG, cross, tint, words
from _t3_08 import tail

ROOT = Path(__file__).resolve().parents[2]
SULFUR = "#B45309"


def pack(c, x, y, w, h, lines, kind="bottle", colour=MASS, number="", line=0.4, size="small"):
    """A pack with its label: the body is w wide and h high, with the middle of its floor at (x, y). The top tells the kind."""
    a, b, top = x - w / 2, x + w / 2, y + h
    if kind == "bottle":
        c.polygon([(x - 0.45, top), (x + 0.45, top), (x + 0.24, top + 0.2), (x + 0.24, top + 0.34), (x - 0.24, top + 0.34), (x - 0.24, top + 0.2)], fill=tint(colour, 0.9), color=colour, width=0.8, layer=FILL)
        c.polygon([(x - 0.3, top + 0.34), (x + 0.3, top + 0.34), (x + 0.3, top + 0.5), (x - 0.3, top + 0.5)], fill=tint(colour, 0.35), color=colour, width=0.8, layer=FILL)
    elif kind == "can":
        c.polygon([(a + 0.25, top), (b - 0.25, top), (b - 0.55, top + 0.22), (a + 0.55, top + 0.22)], fill=tint(colour, 0.7), color=colour, width=0.8, layer=FILL)
        c.polygon([(x - 0.16, top + 0.22), (x + 0.16, top + 0.22), (x + 0.16, top + 0.42), (x - 0.16, top + 0.42)], fill=tint(colour, 0.35), color=colour, width=0.8, layer=FILL)
    elif kind == "box":
        c.polygon([(a, top), (b, top), (b - 0.3, top + 0.35), (a + 0.3, top + 0.35)], fill=tint(colour, 0.8), color=colour, width=0.8, layer=FILL)
    elif kind == "bag":
        n = 12
        c.polygon([(a, top)] + [(a + w * i / n, top + (0.3 if i % 2 else 0.16)) for i in range(n + 1)] + [(b, top)], fill=tint(colour, 0.8), color=colour, width=0.8, layer=FILL)
    elif kind == "jar":
        c.polygon([(a + 0.2, top), (b - 0.2, top), (b - 0.2, top + 0.32), (a + 0.2, top + 0.32)], fill=tint(colour, 0.5), color=colour, width=0.8, layer=FILL)
    c.polygon([(a, y), (b, y), (b, top), (a, top)], fill=tint(colour, 0.93), color=colour, width=1, layer=FILL)
    words(c, x, y + h / 2, lines, line=line, size=size)
    if number:
        c.circle((a + 0.22, top + 0.3), 0.21, fill="white", color=colour, width=0.8)
        c.text((a + 0.22, top + 0.3), number, pos="center", size="small", gap=0)


def world():
    """The use of the six groups of gases in thousands of tonnes, weighted by the harm to ozone: year -> dict."""
    with open(ROOT / "data/T3/ozone-gases/extract/world.csv", encoding="utf-8") as f:
        return {int(r.pop("year")): {k: float(v) / 1000 for k, v in r.items()} for r in csv.DictReader(f)}


def leaky(years=100, hold=30, down=10, leak=0.1, loss=0.01):
    """Three lists for the years 0, 1, 2 ...: the use, the store and the gas in the air. The use is 100 for `hold` years."""
    use, store, air = [100.0], [0.0], [0.0]
    for t in range(1, years + 1):
        u = 100.0 if t <= hold else max(0.0, 100.0 * (1 - (t - hold) / down))
        air.append(air[-1] * (1 - loss) + store[-1] * leak)
        store.append(store[-1] * (1 - leak) + u)
        use.append(u)
    return use, store, air


# the twenty substances: (does harm, on the list, tested)
TWENTY = [(True, True, True)] * 3 + [(True, False, False)] * 4 + [(False, False, True)] * 5 + [(False, False, False)] * 8


def substance(c, x, y, harm, tested, r=0.13):
    """A cross does harm, a dot does none, and a thin ring round it says that nobody has tested it."""
    if harm:
        cross(c, x, y, r=0.8 * r)
    else:
        c.circle((x, y), 0.75 * r, fill=MASS, color=MASS, width=0.7)
    if not tested:
        c.circle((x, y), 1.75 * r, color=GREY, width=0.8, dash="dashed")


def bottles():
    """The 64 bottles: (grams of the body, grams of the cap, grams of the bottle next to it)."""
    return [(16 * (1 + b), 4 * (1 + k), n) for b, k, n in product((0.2, 0, -0.1, -0.3), (0.2, 0, -0.1, -0.3), (14, 18, 22, 26))]


def fit(bottle, parts, percent=10):
    """Does this bottle fit a claim with so many parts?"""
    body, cap, near = bottle
    now = body + cap
    ways = [body < 16, cap < 4, now < 20, now < near]
    if parts == 0:
        return any(ways)
    if parts == 1:
        return ways[2] or ways[3]
    if parts == 2:
        return ways[2]
    return 1 - now / 20 >= percent / 100 - 1e-9


def fits(parts, percent=10):
    """How many of the 64 bottles fit a claim with so many parts."""
    return sum(fit(b, parts, percent) for b in bottles())


def ring(c, x, y, s, colour="ink", width=1.3):
    """A ring of six carbon atoms with a corner to the left and one to the right."""
    p = [(x + s * math.cos(math.pi * k / 3), y + s * math.sin(math.pi * k / 3)) for k in range(6)]
    c.polygon(p, fill=None, color=colour, width=width)
    for k in (0, 2, 4):
        q = [(x + 0.8 * (a - x), y + 0.8 * (b - y)) for a, b in (p[k], p[(k + 1) % 6])]
        c.segment(*q, color=colour, width=width)


def bisphenol(c, x, y, bridge="A", s=0.6, strong=True):
    """Bisphenol A or S, flat, with the bridge at (x, y)."""
    ink = MASS if bridge == "A" else SULFUR
    if strong:
        c.circle((x, y), max(1.6 * s, 0.82), fill=tint(ink, 0.84), color=None, layer=FILL)
    for side in (-1, 1):
        far = 2.35 * s
        end = 0.0 if bridge == "A" else 0.2
        c.segment((x + side * end, y), (x + side * (far - s), y), width=1.3)
        ring(c, x + side * far, y, s)
        c.segment((x + side * (far + s), y), (x + side * (far + 1.45 * s), y), width=1.3)
        c.text((x + side * (far + 1.52 * s), y), STRUT + ("OH" if side > 0 else "HO"), pos="right" if side > 0 else "left", gap=0)
    for up in (-1, 1):
        if bridge == "A":
            tip = max(0.75 * s, 0.38)
            c.segment((x, y), (x, y + up * tip), color=ink, width=1.3)
            c.text((x, y + up * (tip + 0.22)), STRUT + "CH$_3$", pos="center", color=ink, gap=0)
        else:
            tip = max(0.8 * s, 0.46)
            for d in (-0.05, 0.05):
                c.segment((x + d, y + up * 0.24), (x + d, y + up * tip), color=ink, width=1.3)
            c.text((x, y + up * (tip + 0.21)), STRUT + "O", pos="center", color=ink, gap=0)
    if bridge == "S":
        c.text((x, y), STRUT + "S", pos="center", color=ink, gap=0)


def sieve(c, x, y, w, colour, holes=9):
    """A sieve seen from the side."""
    c.path([(x - w / 2, y + 0.45), (x - w / 2 + 0.12, y), (x + w / 2 - 0.12, y), (x + w / 2, y + 0.45)], color=colour, width=1.6)
    for i in range(1, holes):
        u = x - w / 2 + 0.12 + (w - 0.24) * i / holes
        c.segment((u, y - 0.09), (u, y + 0.09), color=colour, width=1)


_u, _s, _a = leaky()
assert round(_s[30], 1) == max(round(v, 1) for v in _s) == 957.6 and round(_s[40], 1) == 571.4 and round(_s[62], 1) == 56.3 and _a.index(max(_a)) == 48
assert [sum(on for _, on, _ in TWENTY), sum(not t for *_, t in TWENTY), sum(h for h, *_ in TWENTY)] == [3, 12, 7]
assert [fits(0), fits(1), fits(2)] == [54, 48, 40] and [fits(3, p) for p in (5, 10, 15, 20, 25, 30, 35)] == [32, 24, 16, 16, 8, 4, 0]

__all__ = ["ROOT", "SULFUR", "TWENTY", "WRONG", "bisphenol", "bottles", "fit", "fits", "leaky", "pack", "ring", "sieve", "substance", "tail", "world"]
