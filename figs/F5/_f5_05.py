"""Shared by the figures of F5, Chapter 5: the points of the chapter, a second program for fitting, and small signs.

The curves do not come from the Go program. `fit` walks downhill with the least squares of numpy, and the numbers of the text are
checked here and in the programs of the figures with an `assert`, so that a picture and a listing are two ways to one answer.
A measured reading is a filled dot. A computed point without error is a small plus sign. An invented or a simulated reading is
an open ring, and the word stands in the figure.
"""

import csv
import functools
import os
from types import SimpleNamespace

import numpy as np
from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint
from _f5_01 import FINE, PAPER, card, code, cross, lines, row, tick, tt

from chb.figlib import FILL, FULL, figure
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SOFT = "#94A3B8"

T21 = np.linspace(0, 4, 21)                                # min, the 21 points of the opening
Y21 = np.exp(-T21)
T4, Y4 = np.array([0.0, 1, 2, 3]), np.array([1.0, 0.6, 0.4, 0.2])   # the four invented points of Section 2


def total(f, x, y):
    """The sum of the squares of all misses."""
    with np.errstate(over="ignore", invalid="ignore"):
        s = float(((np.asarray(y) - f(np.asarray(x, float))) ** 2).sum())
    return s if np.isfinite(s) else float("inf")


def r2(f, x, y):
    y = np.asarray(y, float)
    return 1 - total(f, x, y) / float(((y - y.mean()) ** 2).sum())


def fit(f, x, y, start, most=300):
    """The careful walk for the model f(x, *p): the numbers p, their uncertainties u, how strongly the first two are tied,
    the misses r, the sum of squares and the places of the walk."""
    x, y, p = np.asarray(x, float), np.asarray(y, float), np.array(start, float)

    def slopes(q):
        out = []
        for j in range(len(q)):
            h = 1e-6 * abs(q[j]) + 1e-9
            up, down = q.copy(), q.copy()
            up[j] += h
            down[j] -= h
            out.append((f(x, *up) - f(x, *down)) / (2 * h))
        return np.array(out).T
    s, way = total(lambda t: f(t, *p), x, y), [p.copy()]
    for _ in range(most):
        d, part, old = np.linalg.lstsq(slopes(p), y - f(x, *p), rcond=None)[0], 1.0, s
        while part > 1e-9:
            q = p + part * d
            new = total(lambda t, q=q: f(t, *q), x, y)
            if new <= s:
                p, s = q, new
                way.append(p.copy())
                break
            part /= 2
        if part <= 1e-9 or old - s <= 1e-13 * old:
            break
    j = slopes(p)
    cov = np.linalg.inv(j.T @ j) * s / max(1, len(x) - len(p))
    u = np.sqrt(np.diag(cov))
    return SimpleNamespace(p=p, u=u, tied=float(cov[0, 1] / u[0] / u[1]) if len(p) > 1 else 0.0, r=y - f(x, *p), s=s, way=np.array(way),
                           miss=float(np.sqrt(s / len(x))))


# ------------------------------------------------------------------------------- the 18 runs of an enzyme (frere2023)
def _table(*path):
    with open(os.path.join(ROOT, "data", *path), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def dye_left(s0, km, v, t):
    """The dye that is left at the time t: s0 - s + km ln(s0/s) = v t, by Newton's method."""
    s0 = np.asarray(s0, float)
    s = s0 * np.exp(-v * t / km)
    for _ in range(40):
        s = s + (s0 - s + km * np.log(s0 / s) - v * t) / (1 + km / s)
    return s


@functools.cache
def enzyme():
    """run: (times in s, dye that is left in micromol/L)."""
    end = {r["run"]: float(r["absorbance_end"]) for r in _table("P4", "frere-enzyme", "extract", "runs.csv")}
    out = {}
    for r in _table("P4", "frere-enzyme", "extract", "readings.csv"):
        out.setdefault(r["run"], []).append((float(r["time_s"]), (end[r["run"]] - float(r["absorbance"])) / 0.015))
    return {k: tuple(np.array(v).T) for k, v in out.items()}


def fit_runs(names, start=(30, 0.5)):
    """K_M and V for some runs together; a run may stand in the list more than once."""
    runs = [enzyme()[n] for n in names]
    t, y = np.concatenate([a for a, _ in runs]), np.concatenate([b for _, b in runs])
    s0 = np.concatenate([np.full(len(a), b[0]) for a, b in runs])
    return fit(lambda x, km, v: dye_left(s0, km, v, x), t, y, start)


@functools.cache
def whole():
    f = fit_runs(tuple(enzyme()))
    assert len(enzyme()) == 18 and len(f.r) == 405 and f"{f.p[0]:.1f} {f.p[1]:.3f} {f.tied:.3f}" == "30.2 0.551 0.967"
    return f


@functools.cache
def bags(n=300, seed=1921):
    """The constants of n bags of 18 runs, drawn with the die of the chapter."""
    names, state, out = list(enzyme()), seed, []
    for _ in range(n):
        chosen = []
        for _ in names:
            state = state * 16807 % 2147483647
            chosen.append(names[state % len(names)])
        out.append(fit_runs(chosen).p)
    return np.array(out)


# ------------------------------------------------------------------------------- run 26 of 1921 (daniels1921)
_run = [r for r in _table("P2", "daniels-johnston-1921", "extract", "run-26.csv") if r["t_min"] != "inf"]
T26, P26, END26 = np.array([float(r["t_min"]) for r in _run]), np.array([float(r["p_mmHg"]) for r in _run]), 331.3
assert len(T26) == 16


# ------------------------------------------------------------------------------- signs
def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def pluses(c, f, xs, ys, color="ink", r=0.075, width=1.1):
    """Computed points without error: small plus signs."""
    for x, y in zip(xs, ys, strict=True):
        a, b = f(x, y)
        c.segment((a - r, b), (a + r, b), color=color, width=width)
        c.segment((a, b - r), (a, b + r), color=color, width=width)


def dots(c, f, xs, ys, color=RAW, r=1.8):
    """Measured readings: filled dots."""
    for x, y in zip(xs, ys, strict=True):
        c.point(f(x, y), color=color, r=r)


def rings(c, f, xs, ys, color=RAW, r=2.0):
    """Invented or simulated readings: open rings."""
    for x, y in zip(xs, ys, strict=True):
        c.point(f(x, y), color=color, hollow=True, r=r)


def zero(c, f, color="ink", width=0.8):
    """The line at the height zero."""
    c.segment(f(f.xr[0], 0), f(f.xr[1], 0), color=color, width=width)


def sticks(c, f, xs, ys, color=RAW, width=0.9):
    """A thin line from the height zero to each point, as for what is left over."""
    for x, y in zip(xs, ys, strict=True):
        c.segment(f(x, 0), f(x, y), color=color, width=width)


def bar(c, a, b, color="ink", cap=0.09, width=1.2, **kw):
    """A bar with two caps between two points above each other or beside each other."""
    c.segment(a, b, color=color, width=width, **kw)
    flat = abs(a[1] - b[1]) < 1e-9
    for x, y in (a, b):
        c.segment((x - (0 if flat else cap), y - (cap if flat else 0)), (x + (0 if flat else cap), y + (cap if flat else 0)), color=color,
                  width=width, **kw)


__all__ = ["BAD", "CHOSEN", "END26", "FILL", "FINE", "FULL", "GOOD", "LOST", "P26", "PAPER", "RAW", "ROOT", "SOFT", "STRUT", "T21", "T26", "T4", "Y21",
           "Y4", "bags", "bar", "card", "code", "cross", "dots", "dye_left", "enzyme", "figure", "fit", "fit_runs", "frame", "lines", "np",
           "page", "pluses", "r2", "rings", "row", "sticks", "tick", "tint", "total", "tt", "whole", "zero"]
