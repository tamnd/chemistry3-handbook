"""Shared by the figures of F5, Chapter 13: sheets, folders, a person, a screen, and the 18 runs of the enzyme.

A sheet with a grey edge was measured, a blue one was written by a person, and a sheet with a broken edge was made by a program.
The numbers of the runs are computed here in Python from the open readings, and the text has them from the Go program. Each figure
compares the two with an `assert`.
"""

import csv
import functools
import os
from types import SimpleNamespace

import numpy as np
from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint
from _f5_01 import FINE, PAPER, card, code, cross, lines, row, tick, tt

from chb.figlib import FILL, FULL, figure
from chb.figlib import physics as ph
from chb.figlib.tikz import text_size

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
YELLOW, RED = "#F2C230", "#C8452F"                         # the dye before and after the enzyme
AT = 48.9                                                  # s, the moment of the paper


def say(c, x, y, words, room=None, pos="right", **kw):
    """Words from the left (or in the middle) that must fit into a room of so many cm."""
    size = kw.get("size", "")
    if room is not None:
        wide = text_size(words, size or "small")[0]
        assert wide <= room, (words, round(wide, 2), room)
    c.text((x, y), STRUT + words, pos=pos, gap=0, **kw)


def mid(c, x, y, words, room=None, **kw):
    say(c, x, y, words, room, pos="center", **kw)


def sheet(c, x, y, w=0.62, h=0.8, kind="raw", fill=None, rows=3):
    """A sheet of paper with a folded corner. (x, y) is its lower left corner. kind: raw, written or made."""
    ink = {"raw": RAW, "written": CHOSEN, "made": "ink", "bad": BAD}[kind]
    k = 0.28 * min(w, h)
    c.path([(x, y), (x + w, y), (x + w, y + h - k), (x + w - k, y + h), (x, y + h)], closed=True, color=ink, width=1.1,
           dash="dashed" if kind == "made" else "solid", fill=fill or ("#F3F4F6" if kind == "raw" else tint(CHOSEN, 0.9) if kind == "written" else "white"))
    c.path([(x + w - k, y + h), (x + w - k, y + h - k), (x + w, y + h - k)], color=ink, width=0.8)
    for j in range(rows):
        yy = y + (h - k) * (j + 0.7) / (rows + 0.4)
        c.segment((x + 0.16 * w, yy), (x + (0.84 if j % 2 else 0.68) * w, yy), color=ink, width=0.8)


def folder(c, x, y, w=0.8, h=0.6, color=RAW, dash="solid", fill=None):
    """A folder as on a screen. (x, y) is its lower left corner."""
    c.path([(x, y), (x + w, y), (x + w, y + 0.82 * h), (x + 0.5 * w, y + 0.82 * h), (x + 0.4 * w, y + h), (x + 0.06 * w, y + h), (x, y + 0.9 * h)],
           closed=True, color=color, width=1.2, dash=dash, fill=fill or tint(color, 0.78))


def screen(c, x0, y0, x1, y1, fill=PAPER):
    """A screen on a foot. The box is the glass."""
    c.rounded_rect(x0 - 0.12, y0 - 0.12, x1 + 0.12, y1 + 0.12, 0.15, color="ink", width=1.2, fill="#3F4754")
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="ink", width=0.7)
    m = (x0 + x1) / 2
    c.polygon([(m - 0.25, y0 - 0.12), (m + 0.25, y0 - 0.12), (m + 0.4, y0 - 0.5), (m - 0.4, y0 - 0.5)], fill="#9AA3AF", color="ink", width=0.8)


def person(c, x, y, h=2.0, color=CHOSEN, face="#E9C9A6"):
    """A person who sits or stands, seen from the front: a head and shoulders. (x, y) is the middle of the lower edge."""
    r = 0.24 * h
    c.path([(x - 0.42 * h, y), (x - 0.38 * h, y + 0.32 * h), (x - 0.16 * h, y + 0.47 * h), (x + 0.16 * h, y + 0.47 * h), (x + 0.38 * h, y + 0.32 * h),
            (x + 0.42 * h, y)], closed=True, color="ink", width=1.0, fill=tint(color, 0.55))
    c.circle((x, y + 0.72 * h), r, color="ink", width=1.0, fill=face)
    c.path([(x - r, y + 0.76 * h), (x - 0.8 * r, y + 0.92 * h), (x, y + 0.99 * h), (x + 0.8 * r, y + 0.92 * h), (x + r, y + 0.76 * h), (x + 0.5 * r, y + 0.86 * h),
            (x - 0.5 * r, y + 0.86 * h)], closed=True, color="ink", width=0.9, fill="#4B3B30")
    for d in (-0.36, 0.36):
        c.point((x + d * r, y + 0.72 * h), color="ink", r=1.0)


def cuvette(c, x, y, w=0.7, h=1.9, fill=YELLOW, level=0.75):
    """A glass cell for the light. (x, y) is its lower left corner."""
    c.polygon([(x, y), (x + w, y), (x + w, y + level * h), (x, y + level * h)], fill=tint(fill, 0.25), color=None)
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], color="ink", width=1.3)


def arrow(c, p, q, color="ink", width=1.3, **kw):
    c.arrow(p, q, color=color, width=width, **kw)


def bead(c, x, y, r=0.27, color=CHOSEN, k=0.75, words="", dash="solid", size=FINE):
    c.circle((x, y), r, color=color, width=1.4, fill=tint(color, k), dash=dash)
    if words:
        c.text((x, y), STRUT + words, size=size)


# ------------------------------------------------------------------------------- the 18 runs of an enzyme (frere2023)
def _table(name):
    with open(os.path.join(ROOT, "data", "P4", "frere-enzyme", "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


@functools.cache
def runs():
    """One record for each run: name, line of the reading just before 48.9 s, planned start, end, times t, absorbances a, dye s, and the dot."""
    out = {}
    for r in _table("runs.csv"):
        out[r["run"]] = SimpleNamespace(name=r["run"], plan=float(r["start_uM"]), end=float(r["absorbance_end"]), endtext=r["absorbance_end"], t=[], a=[], line=0)
    for k, r in enumerate(_table("readings.csv")):
        q = out[r["run"]]
        q.line = q.line or k + 2
        q.t.append(float(r["time_s"]))
        q.a.append(r["absorbance"])
    for q in out.values():
        q.t = np.array(q.t)
        q.s = (q.end - np.array([float(a) for a in q.a])) / 0.015
        q.s0 = float(q.s[0])
        q.near = int(np.searchsorted(q.t, AT)) - 1          # the place of the reading just before 48.9 s
        q.line += q.near
        q.left = float(np.interp(AT, q.t, q.s))
        q.rate, q.log = (q.s0 - q.left) / (AT / 60), float(np.log(q.s0 / q.left)) / (AT / 60)
    r = out["403"]
    assert len(out) == 18 and f"{r.line} {r.s0:.2f} {r.rate:.2f} {r.log:.3f}" == "179 22.00 11.77 0.703"
    return out


def dots_of():
    """The three columns of rates.csv: start, mean rate, logarithm."""
    q = list(runs().values())
    return np.array([r.s0 for r in q]), np.array([r.rate for r in q]), np.array([r.log for r in q])


def dye_left(s0, km, v, t):
    """The dye that is left at the time t: s0 - s + km ln(s0/s) = v t, by Newton's method."""
    s = s0 * np.exp(-v * np.asarray(t, float) / km)
    for _ in range(40):
        s = s + (s0 - s + km * np.log(s0 / s) - v * t) / (1 + km / s)
    return s


@functools.cache
def curve_a():
    """K and V of plot A, v = V s / (K + s), by going down with small steps (Gauss and Newton)."""
    s, v, _ = dots_of()
    k, big = 40.0, 35.0
    for _ in range(60):
        j = np.stack([-big * s / (k + s) ** 2, s / (k + s)], axis=1)
        dk, dv = np.linalg.lstsq(j, v - big * s / (k + s), rcond=None)[0]
        k, big = k + dk, big + dv
    assert f"{k:.1f} {big:.1f}" == "48.7 37.7", (k, big)
    return float(k), float(big)


@functools.cache
def line_c():
    """K and V of plot C: the mean rate against the logarithm is a straight line with the slope -K and the height V."""
    _, v, x = dots_of()
    slope, height = np.polyfit(x, v, 1)
    assert f"{-slope:.1f} {height:.1f}" == "29.1 32.3", (slope, height)
    return float(-slope), float(height)


__all__ = ["AT", "BAD", "CHOSEN", "FILL", "FINE", "FULL", "GOOD", "LOST", "PAPER", "RAW", "RED", "ROOT", "STRUT", "YELLOW", "arrow", "bead", "card", "code",
           "cross", "curve_a", "cuvette", "dots_of", "dye_left", "figure", "folder", "line_c", "lines", "mid", "np", "page", "person", "ph", "row", "runs", "say",
           "screen", "sheet", "text_size", "tick", "tint", "tt"]
