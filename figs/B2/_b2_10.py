"""Shared by the figures of B2, Chapter 10: the wall, the machines in it, the lock of a pump, a mitochondrion, and the model of a row of carriers.

    page(c, FULL, H)
    wall(c, 0.3, 13.2, 3.4, 4.6)                   # outside is above, inside is below, in every figure
    machine(c, 1.0, 3.1, 2.6, 4.9, "I")
    lock(c, 5.0, 4.0, up=False, down=True)         # a pump that is open to the inside
    shares = row(4, 4.0, times)                    # the loaded shares of four carriers and the oxygen that is left
"""

import csv
import math

from _b2 import CARBON, ELECTRON, GIBBS, GREY, LABEL, PROTON, RIGHT, STRUT, WRONG, cross, hook, note, page, proton, tray
from _b2_04 import IRON, OXYGEN, SMALL, SULFUR, Scale, ball, bend, electron, lines, mol, np, rest, say, volts
from _b2_map import Map
from _b2_numbers import LADDER, F
from _b2_plot import Plot, card, rect
from chb.figlib import BACK, FULL, figure, tint

BODY = "#475569"                                   # the machines of protein
WATER = "#0E7490"
NAD, Q, CYT, AIR = (LADDER[k][0] for k in ("NAD+ / NADH", "ubiquinone / QH2", "cytochrome c", "O2 / H2O"))
FALLS = {"I": Q - NAD, "III": CYT - Q, "IV": AIR - CYT}
WORTH = {k: 2 * F * v for k, v in FALLS.items()}   # kJ for a mole of NADH
LIFTED = {"I": 4, "III": 4, "IV": 2, "II": 0}      # H+ that appear outside for two electrons
CHARGES = {"I": 4, "III": 2, "IV": 4, "II": 0}
PRICE = 17.4                                       # kJ for a mole of charge
assert [round(WORTH[k], 1) for k in ("I", "III", "IV")] == [75.3, 34.7, 110.0] and sum(LIFTED.values()) == sum(CHARGES.values()) == 10


def wall(c, x0, x1, y0, y1, r=0.1, back=True):
    """A membrane from the side: two rows of heads and oil between them. On a card it must not go to the back."""
    where = {"layer": BACK} if back else {}
    rect(c, x0, y0, x1, y1, tint(GREY, 0.9), **where)
    n = max(2, round((x1 - x0) / (2.3 * r)))
    for k in range(n):
        for y in (y0, y1):
            c.circle((x0 + (k + 0.5) * (x1 - x0) / n, y), r, n=12, fill=tint(GREY, 0.55), color=GREY, width=0.4, **where)


def machine(c, x0, y0, x1, y1, words="", light=0.8, r=0.22):
    c.rounded_rect(x0, y0, x1, y1, r, color=BODY, width=1.4, fill=tint(BODY, light))
    if words:
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), STRUT + r"\textbf{" + words + "}", gap=0)


def lock(c, x, y, up=False, down=True, full=False, w=1.5, h=2.2, words=""):
    """A pump with its middle at (x, y). up and down say which gate is open; full puts an H+ on its place."""
    machine(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    g = 0.24
    for way, s in ((up, 1), (down, -1)):
        a, b = y + s * 0.2, y + s * h / 2
        if way:
            rect(c, x - g, min(a, b + s * 0.02), x + g, max(a, b + s * 0.02), "white")
            for u in (-g, g):
                c.segment((x + u, a), (x + u, b), color=BODY, width=1.2)
        else:
            v = y + s * (h / 2 - 0.35)
            c.segment((x - g - 0.1, v), (x + g + 0.1, v), color=GIBBS, width=2.6)
    c.circle((x, y), 0.29, fill="white", color=BODY, width=1.2)
    if full:
        proton(c, x, y, 0.17)
    if words:
        say(c, x, y - h / 2 - 0.35, words)


def cyt(c, x, y, full=True, r=0.3, words=""):
    """Cytochrome c: a round protein with its iron, with one electron or without."""
    c.circle((x, y), r, fill=tint(IRON, 0.75) if full else "white", color=IRON, width=1.4)
    if full:
        electron(c, x, y, 0.26 * r)
    if words:
        say(c, x, y - r - 0.24, words)


def oval(x, y, a, b, n=60, turn=0):
    t = math.radians(turn)
    return [(x + a * math.cos(u) * math.cos(t) - b * math.sin(u) * math.sin(t), y + a * math.cos(u) * math.sin(t) + b * math.sin(u) * math.cos(t))
            for u in (2 * math.pi * k / n for k in range(n))]


def folds(x, y, a, b, n=4, w=0.16):
    """The inner membrane as a closed line: an oval with n fingers from above and n from below."""
    top = lambda u: b * math.sqrt(max(0.0, 1 - (u / a) ** 2))
    step = 2 * a / (2 * n + 1)
    out = []
    for s, first in ((1, 0), (-1, 1)):
        side = [(-a + 0.5 * step * 0.2, 0.0)]
        at = [-a + step * (2 * k + 1 + first) for k in range(n)]
        u = -a
        while u < a:
            side.append((u, s * top(u)))
            u += a / 40
        path = []
        for u, v in side:
            if not any(abs(u - f) < 2 * w for f in at):
                path.append((u, v))
        for f in at:
            low = -s * 0.4 * top(f)
            arc = [(f - w * math.cos(q), low - s * w * math.sin(q)) for q in (math.pi * k / 10 for k in range(11))]
            path += [(f - 2 * w, s * top(f - 2 * w)), (f - 1.15 * w, s * (top(f) - w)), *arc, (f + 1.15 * w, s * (top(f) - w)), (f + 2 * w, s * top(f + 2 * w))]
        order = []                                  # from left to right, and each finger down and up again
        for p in path:
            order.append(p)
        plain = sorted((p for p in order if not any(abs(p[0] - f) <= 2 * w + 1e-9 for f in at)), key=lambda p: p[0])
        fingers = [path[len(path) - len(at) * 15 + 15 * k: len(path) - len(at) * 15 + 15 * (k + 1)] for k in range(len(at))]
        row_, k = [], 0
        for p in plain:
            while k < len(at) and p[0] > at[k]:
                row_ += fingers[k]
                k += 1
            row_.append(p)
        for q in fingers[k:]:
            row_ += q
        out += row_ if s == 1 else row_[::-1]
    return [(x + u, y + v) for u, v in out]


def mitochondrion(c, x, y, a, b, n=4, w=0.16, width=1.4):
    c.polygon(oval(x, y, a, b), fill="#FEF3E2", color="#B45309", width=width)
    c.polygon(folds(x, y, 0.92 * a, 0.86 * b, n, w), fill="#FBD9A8", color="#B45309", width=width)


def person(c, x, y, s=1.0, color=GREY):
    """A head and shoulders, seen from the front. (x, y) is the middle of the head."""
    pts = [(-1.0, -1.75), (-0.95, -1.2), (-0.7, -0.88), (-0.24, -0.72), (-0.24, -0.4), (0.24, -0.4), (0.24, -0.72), (0.7, -0.88), (0.95, -1.2), (1.0, -1.75)]
    c.polygon([(x + s * u, y + s * v) for u, v in pts], fill=tint(color, 0.75), color=color, width=1.1)
    c.circle((x, y), 0.48 * s, fill=tint(color, 0.75), color=color, width=1.1)
    c.path([(x - 0.12 * s, y - 0.24 * s), (x + 0.12 * s, y - 0.24 * s)], color=color, width=1.1)


def oxygen(c, x, y, r=0.24, marked=True):
    """An oxygen atom. A marked one has a ring around it."""
    if marked:
        c.circle((x, y), 1.32 * r, fill="white", color=LABEL, width=1.3)
    c.circle((x, y), r, fill=OXYGEN, color=OXYGEN, width=0.6)


def two(c, x, y, r=0.24, marked=True):
    """A molecule of O2."""
    oxygen(c, x - 1.2 * r, y, r, marked)
    oxygen(c, x + 1.2 * r, y, r, marked)


def water(c, x, y, r=0.24, marked=True):
    for s in (-1, 1):
        c.circle((x + s * 1.15 * r, y - 0.85 * r), 0.6 * r, fill="white", color=GREY, width=1.0)
    oxygen(c, x, y, r, marked)


def dioxide(c, x, y, r=0.24, marked=False):
    for s in (-1, 1):
        oxygen(c, x + s * 1.8 * r, y, r, marked)
    c.circle((x, y), 0.95 * r, fill=CARBON, color=CARBON, width=0.6)


def volts_axis(c, s, x, ticks, words="V, pH 7"):
    c.segment((x, s.high + 0.15), (x, s.low - 0.15), width=0.9)
    for e in ticks:
        c.segment((x - 0.09, s(e)), (x, s(e)), width=0.7)
        say(c, x - 0.17, s(e), ("$-$" if e < -1e-9 else "+" if e > 1e-9 else "") + f"{abs(e):.1f}", "left", size=SMALL)
    say(c, x - 0.6, s.high + 0.5, words, "right", "mutedtext", SMALL)


def row(n, oxygen_left, times, fill=1.0, burn=2.0, step=0.005):
    """The model of data/B2/invented-pulse: n carriers with one electron each; the numbers at each time are their shares and the oxygen."""
    def speed(s):
        r, x = s[:n], s[n]
        hop = [fill * (1 - r[0]), *(r[i] * (1 - r[i + 1]) for i in range(n - 1)), burn * r[-1] * x / (x + 0.1)]
        return [hop[i] - hop[i + 1] for i in range(n)] + [-hop[n]]

    def go(s, d, h):
        return [u + h * v for u, v in zip(s, d, strict=True)]
    s, out = [1.0] * n + [oxygen_left], []
    want = {round(t / step) for t in times}
    for k in range(max(want) + 1):
        if k in want:
            out.append(s[:])
        a = speed(s)
        b = speed(go(s, a, step / 2))
        d = speed(go(s, b, step / 2))
        e = speed(go(s, d, step))
        s = [max(0.0, u + step / 6 * (p + 2 * q + 2 * v + w)) for u, p, q, v, w in zip(s, a, b, d, e, strict=True)]
    return out


def pulse():
    """The table of the data set: the times, and a line of numbers for each carrier and for the oxygen."""
    with open("data/B2/invented-pulse/extract/pulse.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return [float(r["time_hops"]) for r in rows], {k: [float(r[k]) for r in rows] for k in rows[0] if k != "time_hops"}


__all__ = ["AIR", "BACK", "BODY", "CARBON", "CHARGES", "CYT", "ELECTRON", "F", "FALLS", "FULL", "GIBBS", "GREY", "IRON", "LABEL", "LADDER", "LIFTED", "Map", "NAD", "OXYGEN", "PRICE",
           "PROTON", "Plot", "Q", "RIGHT", "SMALL", "STRUT", "SULFUR", "Scale", "WATER", "WORTH", "WRONG", "ball", "bend", "card", "cross", "cyt", "dioxide", "electron", "figure",
           "folds", "hook", "lines", "lock", "machine", "mitochondrion", "mol", "note", "np", "oval", "oxygen", "page", "person", "proton", "pulse", "rect", "rest", "row", "say",
           "tint", "tray", "two", "volts", "volts_axis", "wall", "water"]
