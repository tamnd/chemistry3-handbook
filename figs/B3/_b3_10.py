"""Drawings and numbers shared by the figures of B3 Chapter 10, in centimetres (_b3.page).

    repressor(c, 5.0, 2.0)                    the pair of chains on its place; (x, y) is the middle of the DNA under it
    repressor(c, 5.0, 2.0, holds=False, sugar=2)    the shape that lets go, with a sugar in each pocket
    polymerase(c, 5.0, 2.0); helper(c, 3.0, 2.0)
    gene(c, 6.0, 2.0, 3.0, "door")            a gene as a broad arrow; x is its left end
    grape(c, x, y), milk(c, x, y), allo(c, x, y)    the sugars as small rings
    strip(c, x, y, w, h, spells(5, 1))        100 minutes of one place: dark is taken, light is free
    at = logplot(c, 1.5, 1.0, 8, 4, (-1, 3), (-4, 0), "copies", "share")    both scales in steps of ten, given as powers
"""

import csv
import math
import random
from pathlib import Path

from _b3 import DNA, EDGE, GREY, PROTEIN, tint
from _b3_01 import SUGAR_CHAIN, plot, ring, words

BRAKE, WORKER, AID, LIGHT = PROTEIN, "#B45309", "#4D7C0F", "#FDE68A"       # repressor, polymerase, helper, free time
ONE = 1.6605                                                             # nmol/L for one molecule in 1 fL
WRONG_PLACES = 4.6e6
DATA = Path(__file__).resolve().parents[2] / "data" / "B3"


def rows(name):
    with open(DATA / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def weight(copies, energy):
    return copies / WRONG_PLACES * math.exp(energy)


def repressor(c, x, y, s=1.0, holds=True, sugar=0, colour=BRAKE, pale=0.75):
    """Two chains of protein, each with a head at the DNA, a body and a pocket. In the shape that lets go the heads stand too far apart."""
    for d in (-1, 1):
        far, up, lean = (0.42, 0.0, 0.0) if holds else (0.72, 0.38, 14.0)
        hx, hy = x + d * far * s, y + (up + 0.12) * s
        bx, by = x + d * 0.36 * s, y + (up + 1.22) * s
        c.segment((hx, hy + 0.2 * s), (bx, by - 0.5 * s), color=colour, width=2.0)
        c.circle((hx, hy), 0.24 * s, fill=tint(colour, pale - 0.25), color=colour, width=1.0)
        t = math.radians(-d * lean)
        pts = [(0.33 * math.cos(a) * s, 0.62 * math.sin(a) * s) for a in (2 * math.pi * k / 40 for k in range(40))]
        c.polygon([(bx + u * math.cos(t) - v * math.sin(t), by + u * math.sin(t) + v * math.cos(t)) for u, v in pts], fill=tint(colour, pale), color=colour, width=1.1)
        c.circle((bx, by + 0.02 * s), 0.15 * s, fill="white", color=colour, width=0.8)
        if sugar >= (1 if d < 0 else 2):
            ring(c, bx, by + 0.02 * s, 0.13 * s, SUGAR_CHAIN, 0.2)


def polymerase(c, x, y, s=1.0, label="", colour=WORKER):
    pts = [(x + s * 0.95 * math.cos(a) * (1 + 0.08 * math.cos(3 * a)), y + 0.42 * s + s * 0.62 * math.sin(a)) for a in (2 * math.pi * k / 60 for k in range(60))]
    c.polygon(pts, fill=tint(colour, 0.72), color=colour, width=1.2)
    if label:
        words(c, x, y + 0.42 * s, label)


def helper(c, x, y, s=1.0, signal=True):
    c.circle((x, y + 0.38 * s), 0.42 * s, fill=tint(AID, 0.7), color=AID, width=1.2)
    if signal:
        c.circle((x, y + 0.42 * s), 0.13 * s, fill=AID, color=AID, width=0.6)


def dna(c, x, y, w, high=0.13, step=0.62, colour=DNA, pale=0.0):
    """DNA from the side as two waves; y is its middle."""
    n = max(12, round(w / step * 14))
    for shift, k in ((0.0, 0.0), (2.4, 0.4)):
        c.path([(x + w * j / n, y + high * math.sin(2 * math.pi * w / step * j / n + shift)) for j in range(n + 1)], color=tint(colour, max(k, pale)), width=1.3)


def place(c, x, y, w, colour, high=0.17):
    """A stretch of the DNA with a colour of its own; x is its middle."""
    c.rounded_rect(x - w / 2, y - high, x + w / 2, y + high, 0.05, fill=tint(colour, 0.72), color=colour, width=0.8)


def gene(c, x, y, w, label="", colour=DNA, high=0.26, pale=0.8):
    t = min(0.3, 0.3 * w)
    c.polygon([(x, y - high), (x + w - t, y - high), (x + w, y), (x + w - t, y + high), (x, y + high)], fill=tint(colour, pale), color=colour, width=1.0)
    if label:
        words(c, x + (w - 0.5 * t) / 2, y, label)


def grape(c, x, y, r=0.2):
    ring(c, x, y, r, "#6D28D9", 0.6)


def milk(c, x, y, r=0.2):
    c.segment((x - 1.35 * r, y), (x + 1.35 * r, y), color=SUGAR_CHAIN, width=1.2)
    ring(c, x - 1.5 * r, y, r, SUGAR_CHAIN, 0.6)
    ring(c, x + 1.5 * r, y, r, "#6D28D9", 0.6)


def spells(seed, copies, whole=100.0, stay=5.0):
    """What one place does in `whole` minutes: a list of (taken, from, to), with chance."""
    r = random.Random(seed)
    on, t, out = r.random() < copies * ONE / (1 + copies * ONE), 0.0, []
    while t < whole:
        d = r.expovariate(1 / stay if on else copies * ONE / stay)
        out.append((on, t, min(whole, t + d)))
        t, on = t + d, not on
    return out


def free_time(parts):
    return sum(b - a for on, a, b in parts if not on)


def strip(c, x, y, w, h, parts, whole=100.0):
    """The lower left corner is (x, y)."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=LIGHT, color=None)
    for on, a, b in parts:
        if on:
            c.polygon([(x + w * a / whole, y), (x + w * b / whole, y), (x + w * b / whole, y + h), (x + w * a / whole, y + h)], fill=tint(BRAKE, 0.15), color=None)
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color=EDGE, width=0.8)


def power(k):
    return {0: "1", 1: "10", 2: "100", 3: "1000", -1: "0.1", -2: "0.01", -3: "0.001", -4: "0.0001"}[k]


def logplot(c, x, y, w, h, xs, ys, xlabel="", ylabel=""):
    """A graph whose scales go in steps of ten; xs and ys are the powers at the ends. Gives a function from numbers to places."""
    a, b = list(range(xs[0], xs[1] + 1)), list(range(ys[0], ys[1] + 1))
    at = plot(c, x, y, w, h, xs, ys, a, b, xlabel, ylabel, True, [power(k) for k in a], [power(k) for k in b])
    return lambda u, v: at(math.log10(u), math.log10(v))


def halflog(c, x, y, w, h, xs, ys, yticks, xlabel="", ylabel="", ywords=None):
    """The level scale goes in steps of ten and the upright one in equal steps."""
    a = list(range(xs[0], xs[1] + 1))
    at = plot(c, x, y, w, h, xs, ys, a, yticks, xlabel, ylabel, True, [power(k) for k in a], ywords)
    return lambda u, v: at(math.log10(u), v)


def span(a, b, n=120):
    """Numbers from a to b in equal factors."""
    return [a * (b / a) ** (k / n) for k in range(n + 1)]


def open_share(x, locks, w=60.0):
    """The free share with the sugar x (in units of its constant)."""
    return 1 / (1 + w / (1 + x) ** locks)


def dot(c, p, colour, r=0.09):
    c.circle(p, r, fill=colour, color=colour, width=0.6)


__all__ = ["AID", "BRAKE", "DATA", "EDGE", "GREY", "LIGHT", "ONE", "WORKER", "WRONG_PLACES", "dna", "dot", "free_time", "gene", "grape", "halflog", "helper", "logplot", "milk", "open_share", "place", "polymerase", "power", "repressor",
           "rows", "span", "spells", "strip", "weight"]
