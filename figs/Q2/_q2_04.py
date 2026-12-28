"""Shared by the figures of Q2, Chapter 4: the test surface of Müller and Brown as a map, the stored walks of molecules, and small tables.

The surface and the walks on it come from data/Q2/muller-brown (its program fetch.py computes them again here), and the molecules from data/Q2/walks.
"""

import csv
import functools
import importlib.util
import math
from pathlib import Path

import numpy as np
from _q2 import (BACK, BAD, FORCE, GOOD, HF, HYBRID, INK, MEASURED, SLOPE, STRUT, WAVE, bar, box, by_others, card, computed, frame, lines,
                 measured, num, page, pl, tint)

from chb.figlib import FILL, FULL, MAIN, MARK, Camera, figure
from chb.figlib.models import molecule
from chb.figlib.molecules import structure

DATA = Path(__file__).resolve().parents[2] / "data"
KJ, BOHR = 2625.5, 52.918          # kJ/mol for one hartree, pm for one bohr
LEFT, MIDDLE, RIGHT = "#1D4ED8", "#B45309", "#166534"   # the three valleys
WATER, AMMONIA = structure("structures/water.yaml"), structure("structures/ammonia.yaml")


def rows(*path):
    with open(DATA.joinpath(*path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _module():
    spec = importlib.util.spec_from_file_location("muller_brown", DATA / "Q2/muller-brown/fetch.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


MB = _module()


@functools.lru_cache(maxsize=None)
def height(x, y):
    return MB.surface(x, y)[0]


LEVELS = (-140, -120, -100, -80, -60, -40, -20, 0, 20, 40, 80, 160)


def land(c, xr, yr, box, levels=LEVELS, n=110, width=0.6, over=2.2, xticks=(), yticks=(), names=("$x$", "$y$"), aside=0.75):
    """The map of the test surface in a box: closed lines are filled, darker for lower ground. It gives the frame."""
    f = frame(c, xr, yr, box)
    clip = (xr[0], xr[1], yr[0], yr[1])
    low, high = min(levels), max(levels)
    for z in sorted(levels, reverse=True):
        k = (z - low) / (high - low)
        for p in pl.contour(height, clip, z, n=n):
            q = f.pts(p[:, 0], p[:, 1])
            shut = len(p) > 3 and np.allclose(p[0], p[-1]) and height(*p[:-1].mean(axis=0)) < z
            c.path(q, color=tint("#1E3A8A", 0.15 + 0.6 * k), width=width, layer=BACK, closed=shut, fill=tint("#93C5FD", 0.35 + 0.6 * k) if shut else None)
    x0, y0, x1, y1 = box
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=0.8)
    digits = [2 if any(abs(10 * t - round(10 * t)) > 1e-9 for t in ts) else 1 for ts in (xticks, yticks)]
    for t in xticks:
        c.segment(f(t, yr[0]), f(t, yr[0]) + (0, 0.1), color="ink", width=0.8)
        c.text(f(t, yr[0]) - (0, 0.28), num(t, digits[0]), size="footnotesize")
    for t in yticks:
        c.segment(f(xr[0], t), f(xr[0], t) + (0.1, 0), color="ink", width=0.8)
        c.text(f(xr[0], t) - (0.12, 0), num(t, digits[1]), pos="left", gap=0, size="footnotesize")
    if xticks and names[0]:
        c.text((x1 - 0.1, y0 - 0.28), names[0], pos="center", gap=0)
    if yticks and names[1]:
        c.text((x0 - aside, (y0 + y1) / 2), names[1], pos="center", gap=0)
    return f


def inside(f, path):
    """The part of a walk in the window of a map, cut at the edge by a clean stop: the points outside are left out."""
    (x0, x1), (y0, y1) = f.xr, f.yr
    return [p for p in path if x0 <= p[0] <= x1 and y0 <= p[1] <= y1]


def track(c, f, path, color, width=1.2, r=1.4, dots=True, first=True):
    p = [f(*q) for q in path]
    c.path(p, color=color, width=width)
    if dots:
        for q in p[1:]:
            c.point(q, color=color, r=r)
    if first:
        c.point(p[0], color="ink", r=2.4)


def walk(name):
    """The calculations of one stored walk: number, energy, slopes and places in pm, one entry for each calculation."""
    es = [r for r in rows("Q2", "walks", "extract", "steps.csv") if r["walk"] == name]
    ps = [r for r in rows("Q2", "walks", "extract", "places.csv") if r["walk"] == name]
    out = []
    for r in es:
        at = [p for p in ps if p["call"] == r["call"]]
        out.append({"n": int(r["call"]) + 1, "E": float(r["energy_Eh"]), "rms": float(r["slope_rms_Eh_per_bohr"]), "max": float(r["slope_max_Eh_per_bohr"]),
                    "symbols": [p["symbol"] for p in at], "xyz": np.array([[float(p[k]) for k in ("x_pm", "y_pm", "z_pm")] for p in at]),
                    "g": np.array([[float(p[k]) for k in ("gx", "gy", "gz")] for p in at])})
    return out


def angle(xyz):
    """The angle H-O-H in degrees of a water molecule with the oxygen atom first."""
    a, b = xyz[1] - xyz[0], xyz[2] - xyz[0]
    return math.degrees(math.acos(max(-1, min(1, a @ b / np.linalg.norm(a) / np.linalg.norm(b)))))


def middle(c, mol, turn, tilt, scale, at, xyz=None, **kw):
    """A molecule with the middle of its drawing at `at`. It gives the places of the atoms on the page."""
    from chb.figlib.models import EYE, mo, view
    xyz = np.array(mo.solid(mol)[1] if xyz is None else xyz, float)
    xyz = xyz - (xyz.max(axis=0) + xyz.min(axis=0)) / 2
    q = view(xyz, turn, tilt)
    q = q[:, :2] * (EYE / (EYE - q[:, 2]))[:, None]
    at = np.asarray(at, float) - scale * (q.max(axis=0) + q.min(axis=0)) / 2
    molecule(c, mol, turn=turn, tilt=tilt, scale=scale, at=at, xyz=xyz, **kw)
    return [at + scale * p for p in q]


def ball(c, p, symbol, r=0.3):
    from chb.figlib import elements
    c.fixed = 1.0
    elements.atom(c, p, symbol, r, "symbol")


def water(c, at, xyz, scale=0.018, forces=None, k=6.0, turn=0.0, ro=0.36, rh=0.27, color=BAD, push=0.0):
    """A flat water molecule (oxygen first) with its middle at `at`; the places are in pm, and `scale` is cm for one pm. Forces are arrows from the atoms."""
    a = math.radians(turn)
    m = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    q = np.asarray(xyz, float)[:, :2] @ m.T
    q = np.asarray(at, float) + scale * (q - (q.max(axis=0) + q.min(axis=0)) / 2)
    for h in (1, 2):
        c.segment(q[0], q[h], color="ink", width=2.0)
    for i, (s, r) in enumerate((("O", ro), ("H", rh), ("H", rh))):
        ball(c, q[i], s, r)
    if forces is not None:
        for p, g, r in zip(q, np.asarray(forces, float)[:, :2] @ m.T, (ro, rh, rh), strict=True):
            n = np.linalg.norm(g)
            if n > 1e-9:
                u = g / n
                c.arrow(p + (r + push) * u, p + (r + push + k * n) * u, color=color, width=2.0)
    return q


def table(c, x0, y1, widths, body, h=0.5, head=True, colors=None, lines_at=None, size=""):
    """A small table: the first column stands left, the others right in their widths. `body` is a list of rows of words."""
    edge = np.concatenate([[0], np.cumsum(widths)]) + x0
    for i, r in enumerate(body):
        y = y1 - (i + 0.5) * h
        for j, w in enumerate(r):
            kw = {"color": (colors or {}).get((i, j), "muted" if head and i == 0 else "ink"), "size": size}
            if j == 0:
                c.text((edge[0] + 0.1, y), STRUT + w, pos="right", gap=0, **kw)
            else:
                c.text((edge[j + 1] - 0.1, y), STRUT + w, pos="left", gap=0, **kw)
    if head:
        c.segment((edge[0], y1 - h), (edge[-1], y1 - h), color="muted", width=0.7)
    for i in lines_at or ():
        c.segment((edge[0], y1 - i * h), (edge[-1], y1 - i * h), color="light", width=0.6)
    return edge


__all__ = ["AMMONIA", "BACK", "BAD", "BOHR", "Camera", "FILL", "FORCE", "FULL", "GOOD", "HF", "HYBRID", "INK", "KJ", "LEFT", "MAIN", "MARK", "MB", "MEASURED",
           "MIDDLE", "RIGHT", "SLOPE", "STRUT", "WATER", "WAVE", "angle", "ball", "bar", "box", "by_others", "card", "computed", "figure", "frame", "height",
           "inside", "land", "lines", "math", "measured", "middle", "molecule", "np", "num", "page", "pl", "rows", "structure", "table", "tint", "track", "walk", "water"]
