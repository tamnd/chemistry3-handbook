"""Shared by the figures of P4, Chapter 1: the invented film of the cup, run 26 of 1921, a cup on a scale, small signs.

The film is invented: the record comes from the small model below with a fixed seed, and each figure with it says so. The
numbers of the text of the chapter are checked here with an `assert`.
"""

import math
import os
import random

import numpy as np
from _p4 import BACK, FORMED, FORWARD, GREY, HIDDEN, USED, page, tint

from chb.figlib import FILL, FULL, WIDE
from chb.figlib import BACK as UNDER
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CM = 2.54
WATER = "#2F6DB5"

# ------------------------------------------------------------------------------- the invented film of the cup
CO2, VM = 44.009, 24.79e-3                             # g/mol, L/mmol at 25 °C and 1 bar
HEAVIER = (CO2 - 28.96) / 24.79                        # g/L that carbon dioxide has more than air
NS, KB, KS, VH, KD = 3.4, 0.1, 1 / 600, 0.15, 1 / 600  # mmol that the water holds, 1/s, 1/s, L above the water, 1/s


def film(gas=0.50, end=90.0, start=148.90, seed=8, vapour=0.02 / 300, last=300, noise=0.008, dt=0.1):
    """The film of one tablet: for each second (s, reading in g), and what the program knows: (s, gas made, mmol in the
    water, mmol that left the water, L of gas in the cup, true mass in g)."""
    rng, d, out, v = random.Random(seed), 0.0, 0.0, 0.0
    read, true, mmol, before = [], [], gas / CO2 * 1e3, 0.0
    for i in range(round(last / dt) + 1):
        t = i * dt
        if i % 10 == 0:
            m = start - out * CO2 / 1e3 + v * HEAVIER - vapour * t
            true.append((round(t), before, d, out, v, m))
            read.append((round(t), round(m + rng.gauss(0, noise), 2)))
        now = mmol * (1 - max(0, 1 - (t + dt) / end) ** 3)
        new, before = now - before, now
        back = (KB * max(0, d - NS) + KS * d) * dt
        q = 0.5 * new + back
        d += 0.5 * new - back
        out += q
        v += q * VM * (1 - v / VH) - KD * v * dt
    return read, true


RUN1, TRUE1 = film()
RUN2, _ = film(0.49, 100, 149.36, 5)
RUN3, _ = film(0.51, 84, 148.62, 12)
PLAIN, _ = film(0, 90, 144.40, 3)
G1 = dict(RUN1)
assert [G1[t] for t in range(0, 91, 10)] == [148.90, 148.84, 148.80, 148.75, 148.70, 148.66, 148.63, 148.62, 148.61, 148.61]
assert [dict(RUN2)[t] for t in (0, 30, 300)] == [149.35, 149.25, 149.00]
assert [dict(RUN3)[t] for t in (0, 30, 300)] == [148.61, 148.47, 148.25]
MASS1 = {t: m for t, *_, m in TRUE1}                   # g, the true mass at each second

# ------------------------------------------------------------------------------- run 26 of 1921 (daniels1921)
_run = pl.read_table(os.path.join(ROOT, "data", "P2", "daniels-johnston-1921", "extract", "run-26.csv"))
_ok = np.isfinite(_run["t_min"])
START, END = 331.3, 673.7                              # mmHg, the N2O5 at the start and the pressure at the end
T26, P26, GONE26 = (_run[k][_ok] for k in ("t_min", "P_mmHg", "p_mmHg"))
FIT26 = pl.linear_fit(T26, np.log(START - GONE26))
K26 = -FIT26.slope                                     # 1/min
KPA = 0.133322                                         # kPa in one mmHg
assert len(T26) == 16 and round(K26, 4) == 0.0900 and round(START * KPA, 2) == 44.17
PAIR = 809.0                                           # mmHg, the constant of N2O4 -> 2 NO2 at 55 °C that START and END give.
                                                       # The authors put in 813 (0.00123 per mmHg, page 58)


def total(gone, k=PAIR):
    """The pressure of the bulb (mmHg) when `gone` mmHg of N2O5 have reacted: NO2 and its pairs at their balance."""
    x = (-k + math.sqrt(k * k + 8 * k * 2 * gone)) / 4  # single NO2, from x + 2 x^2/k = 2 gone
    return START - gone + gone / 2 + x + x * x / k


assert abs(total(START) - END) < 0.6


# ------------------------------------------------------------------------------- signs
def cup(c, x, y, s=1.0, number="", fizz=0, tablet=None, seed=1, level=0.55, walls=True, plate=True, dry=False):
    """A cup on a pocket scale. (x, y) is the middle of the foot of the scale and s its size in cm for one unit. number is
    what the scale shows, fizz the number of bubbles, tablet the size of the tablet in the water (1: whole)."""
    def at(u, v):
        return x + s * u, y + s * v
    c.path([at(-1.0, 0), at(1.0, 0), at(0.92, 0.5), at(-0.92, 0.5)], closed=True, width=0.8, fill=tint("ink", 0.86))
    if number:
        c.path([at(-0.76, 0.05), at(0.76, 0.05), at(0.76, 0.45), at(-0.76, 0.45)], closed=True, width=0.4, fill="white")
        c.text(at(0, 0.25), number, pos="center", tick=True)
    if plate:
        c.path([at(-0.98, 0.64), at(-0.86, 0.55), at(0.86, 0.55), at(0.98, 0.64)], width=1.0, color="muted")
    b, h, w = 0.6, 1.55, 0.5
    if walls:
        top = b + 0.04 + level * h
        c.path([at(-w, top), at(-w, b), at(w, b), at(w, top)], closed=True, color=None, fill=tint(WATER, 0.8), layer=FILL)
        c.segment(at(-w, top), at(w, top), color=WATER, width=0.6)
        c.path([at(-w, b + h), at(-w, b), at(w, b), at(w, b + h)], width=1.0)
        if tablet:
            c.path([at(-0.26 * tablet, b + 0.05), at(0.26 * tablet, b + 0.05), at(0.26 * tablet, b + 0.05 + 0.14 * tablet),
                    at(-0.26 * tablet, b + 0.05 + 0.14 * tablet)], closed=True, width=0.6, color=USED, fill=tint(USED, 0.6))
        rnd = random.Random(seed)
        for _ in range(fizz):
            u, v = rnd.uniform(-0.4, 0.4), rnd.uniform(b + 0.24, top - 0.04)
            c.circle(at(u, v), s * rnd.uniform(0.025, 0.05), n=24, width=0.5, color=FORMED, fill="white")
    return at


def frame(c, xr, yr, box):
    return pl.Frame(c, xr, yr, box=box)


def rings(c, f, xs, ys, color=USED, r=1.7):
    """Invented readings: open rings."""
    for x, y in zip(xs, ys, strict=True):
        c.point(f(x, y), color=color, hollow=True, r=r)


def dots(c, f, xs, ys, color=USED, r=1.7):
    """Measured readings: filled dots."""
    for x, y in zip(xs, ys, strict=True):
        c.point(f(x, y), color=color, r=r)


def lines(c, x, y, *words, step=0.42, pos="right", gap=0, **kw):
    """Some lines of words under each other."""
    for i, w in enumerate(words):
        c.text((x, y - i * step), w, pos=pos, gap=gap, **kw)


def card(c, x0, y0, x1, y1, color="muted", fill="white", r=0.12, width=0.7):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, layer=UNDER)


__all__ = ["BACK", "CM", "CO2", "END", "FILL", "FIT26", "FORMED", "FORWARD", "FULL", "G1", "GONE26", "GREY", "HIDDEN", "K26", "KPA",
           "MASS1", "P26", "PLAIN", "RUN1", "RUN2", "RUN3", "START", "T26", "TRUE1", "UNDER", "USED", "WATER", "WIDE", "card",
           "cup", "dots", "film", "frame", "lines", "np", "page", "pl", "rings", "tint", "total"]
