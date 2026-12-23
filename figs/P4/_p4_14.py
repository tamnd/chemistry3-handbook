"""Shared by the figures of P4, Chapter 14: a product that helps itself, the two equations of Lotka, a closed vessel that swings, the
model of Field and Noyes with two equations, and the open record of five runs (data/P4/bz-cell).

All curves come from the method of Runge and Kutta with a fixed step, in plain Python. The numbers of the text of the chapter are checked
here with an `assert`. Nothing here is a mixture: the models have no unit, and the record is a voltage against the time.
"""

import math
import os

from _p4_01 import (BACK, FILL, FORMED, FORWARD, FULL, GREY, HIDDEN, UNDER, USED, WIDE, card, dots, frame, lines, np, page, pl, rings,
                    tint)

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
BRAKE, SIGNAL = BACK, FORMED                           # the helper has the colour HIDDEN, its brake BACK, the signal FORMED
PALE, STRONG = "#F7F3E3", "#D9A514"                    # colourless and yellow, as Belousov saw them


def walk(g, s, end, dt, every=1):
    """The run from the state s to the time `end`: a list of (t, *state), one for each `every` steps."""
    out, n = [(0.0, *s)], round(end / dt)
    for i in range(1, n + 1):
        a = g(s)
        b = g(tuple(u + dt / 2 * v for u, v in zip(s, a, strict=True)))
        d = g(tuple(u + dt / 2 * v for u, v in zip(s, b, strict=True)))
        e = g(tuple(u + dt * v for u, v in zip(s, d, strict=True)))
        s = tuple(u + dt / 6 * (p + 2 * q + 2 * r + w) for u, p, q, r, w in zip(s, a, b, d, e, strict=True))
        if i % every == 0:
            out.append((i * dt, *s))
    return out


def column(run, i, k=1.0):
    return [k * row[i] for row in run]


# ------------------------------------------------------------------------------- A + B -> 2 B, with b0 and the time in 1/(k a0)
def helped(t, b0):
    """The part of A that has reacted at the time t, when b0 (parts of a0) was there at the start."""
    e = math.exp((1 + b0) * t)
    return b0 * (e - 1) / (1 + b0 * e)


def steepest(b0):
    return math.log(1 / b0) / (1 + b0)


assert [round(steepest(b), 1) for b in (0.1, 0.01, 0.001, 0.0001)] == [2.1, 4.6, 6.9, 9.2]


# ------------------------------------------------------------------------------- the two equations of Lotka, in parts of the place of rest
def lotka(x, y, end, dt=2e-3):
    return walk(lambda s: (s[0] * (1 - s[1]), s[1] * (s[0] - 1)), (x, y), end, dt)


def once(x0):
    """One round from (x0, 1): the list and the period."""
    run = lotka(x0, 1.0, 12)
    i = next(i for i in range(10, len(run) - 1) if run[i][2] <= 1 < run[i + 1][2])
    a, b = run[i][2], run[i + 1][2]
    return run[:i + 2], run[i][0] + (1 - a) / (b - a) * (run[i + 1][0] - run[i][0])


assert [f"{once(x)[1]:.2f}" for x in (1.05, 1.5, 2)] == ["6.28", "6.38", "6.61"]


def by_hand(x, y, h, n):
    """Steps of h: first x with the old y, and then y with the new x."""
    out = [(x, y)]
    for _ in range(n):
        x += h * x * (1 - y)
        y += h * y * (x - 1)
        out.append((x, y))
    return out


# ------------------------------------------------------------------------------- a closed vessel: A + X = 2 X, X + Y = 2 Y, Y = P
K1, K2, K3, E1, E2, E3 = 1.0, 40.0, 0.6, 1e3, 1e3, 1e3  # the steps forward and their equilibrium constants; the time is in 1/k1


def _closed(s):
    a, x, y, p = s
    r1, r2, r3 = K1 * x * (a - x / E1), K2 * y * (x - y / E2), K3 * (y - p / E3)
    return -r1, r1 - r2, r2 - r3, r3


def gibbs(s):
    """The Gibbs energy of the closed vessel in units of RT for one mole of A at the start, from the three constants."""
    ln = (0.0, math.log(E1), math.log(E1 * E2), math.log(E1 * E2 * E3))
    return sum(n * (math.log(n) - w) for n, w in zip(s, ln, strict=True) if n > 0)


def closed(end, every=10):
    return walk(_closed, (0.96, 0.02, 0.02, 0.0), end, 4e-3, every)


# ------------------------------------------------------------------------------- the model of Field and Noyes with two equations
EPS, Q = 0.04, 8e-4


def field(f):
    return lambda s: ((s[0] * (1 - s[0]) - f * s[1] * (s[0] - Q) / (s[0] + Q)) / EPS, s[0] - s[1])


def noyes(f, x, z, end, every=5):
    """The run of the model: (t, helper x, signal z)."""
    return walk(field(f), (x, z), end, 4e-4, every)


def rest(f):
    b = 1 - Q - f
    return (b + math.sqrt(b * b + 4 * Q * (1 + f))) / 2


def brake(x, z, f):
    """The brake that belongs to a state, in the unit of the model."""
    return f * z / (x + Q)


def ups(run, i=2):
    """The times at which column i goes up through the middle of its range, in the last two thirds of the run."""
    run = run[len(run) // 3:]
    v = [r[i] for r in run]
    m = (max(v) + min(v)) / 2
    return [run[j][0] for j in range(len(run) - 1) if v[j] < m <= v[j + 1]]


assert round(rest(1), 3) == 0.040

# ------------------------------------------------------------------------------- the open record
_s = pl.read_table(os.path.join(ROOT, "data", "P4", "bz-cell", "extract", "signals.csv"))
_p = pl.read_table(os.path.join(ROOT, "data", "P4", "bz-cell", "extract", "peaks.csv"))
TIME = np.asarray(_s["t_s"], float)                    # s
VOLT = {i: np.asarray(_s[f"run{i}_mV"], float) for i in range(1, 6)}
PEAKS = {i: np.asarray(_p["t_s"], float)[np.asarray(_p["run"]) == i] for i in range(1, 6)}
PERIODS = {i: np.asarray(_p["period_s"], float)[np.asarray(_p["run"]) == i] for i in range(1, 6)}
MEDIAN = {i: float(np.median(v)) for i, v in PERIODS.items()}
assert [f"{m:.2f}" for m in MEDIAN.values()] == ["5.51", "5.46", "5.73", "5.33", "6.25"]
MEAN = sum(MEDIAN.values()) / 5
SPREAD = math.sqrt(sum((m - MEAN) ** 2 for m in MEDIAN.values()) / 4)
assert f"{MEAN:.2f} {SPREAD:.2f}" == "5.65 0.36"


def middle(v, half=35):
    """The mean over 14 s around each step: the drift of the record."""
    n = 2 * half + 1
    return np.convolve(np.pad(v, half, mode="edge"), np.ones(n) / n, "valid")


def crossings(t, v, level):
    """The times at which v goes up through the level (a number or a list)."""
    d = np.asarray(v) - level
    return [float(t[i] - d[i] * (t[i + 1] - t[i]) / (d[i + 1] - d[i])) for i in range(len(d) - 1) if d[i] <= 0 < d[i + 1]]


ROUNDS = {i: crossings(TIME, v, middle(v)) for i, v in VOLT.items()}
assert [len(r) - 1 for r in ROUNDS.values()] == [160, 162, 158, 164, 141]


def stretch(run, t0, t1):
    """The record of a run from t0 to t1 in s."""
    m = (TIME >= t0) & (TIME <= t1)
    return TIME[m], VOLT[run][m]


def trace(c, f, xs, ys, color=HIDDEN, width=1.1, **kw):
    """A line through many points of a frame."""
    c.curve(f.pts(xs, ys), color=color, width=width, **kw)


def beaker(c, x, y, w=1.0, h=1.1, fill=None, level=0.72):
    """An open vessel with a liquid; (x, y) is the middle of its foot."""
    if fill:
        c.path([(x - w / 2, y + level * h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * h)], closed=True, color=None, fill=fill,
               layer=FILL)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=0.9)


def ball(c, x, y, word, color, r=0.36):
    """A substance as a round sign with its letter."""
    c.circle((x, y), r, width=0.9, color=color, fill=tint(color, 0.75))
    c.label((x, y), word, pos="center", color=color)


def stops(c, pts, color=BRAKE, width=1.2, bar=0.2):
    """A line that ends in a bar: the sign of a brake."""
    (x0, y0), (x1, y1) = pts[-2], pts[-1]
    d = math.hypot(x1 - x0, y1 - y0)
    u, v = -(y1 - y0) / d * bar, (x1 - x0) / d * bar
    c.path(pts, color=color, width=width, smooth=len(pts) > 2)
    c.segment((x1 - u, y1 - v), (x1 + u, y1 + v), color=color, width=width + 0.4)


__all__ = ["BACK", "BRAKE", "E1", "E2", "E3", "EPS", "FILL", "FORMED", "FORWARD", "FULL", "GREY", "HIDDEN", "MEAN", "MEDIAN", "PALE", "PEAKS", "PERIODS", "Q",
           "ROUNDS", "SIGNAL", "SPREAD", "STRONG", "TIME", "UNDER", "USED", "VOLT", "WIDE", "ball", "beaker", "brake", "by_hand", "card",
           "closed", "column", "crossings", "dots", "field", "frame", "gibbs", "helped", "lines", "lotka", "math", "middle", "noyes", "np",
           "once", "page", "pl", "rest", "rings", "steepest", "stops", "stretch", "tint", "trace", "ups", "walk"]
