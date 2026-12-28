"""M2, Chapter 5, Sections 5.5 and 5.6: narrow and wide lines, a mixture, a glass, and what a record says."""

import csv
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_05 import (
    GOLD,
    HERE,
    MARK,
    POTASH,
    RAY,
    SALT,
    WRONG,
    angle,
    bell,
    data,
    draw,
    frame,
    lines,
    page,
    sticks,
)
from chb.figlib import FULL, WIDE, figure, tint
from chb.figlib import physics as ph


def width(size, at):
    """The full width at half height in degrees of the angle 2 theta, by the rule of Scherrer with 0.9; size in nm."""
    return math.degrees(0.9 * RAY / 1000 / (size * math.cos(math.radians(at / 2))))


@figure("m2-05-width-and-grain", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="One line at 31.7 degrees drawn three times at the same height. For grains of 100 nm it is a needle, for 20 nm it is 0.41 degrees "
            "wide at half its height, and for 10 nm 0.83 degrees.")
def grain(c):
    f = ph.Frame(c, (30, 33.5), (0, 1.1), box=(0, 0, 9.0, 4.6))
    f.axes(r"2\theta", "", r"{}^\circ", xticks=(30, 31, 32, 33), yticks=(), over=0.2)
    x = np.linspace(30, 33.5, 1500)
    for size, color, wide in ((10, POTASH, 1.0), (20, MARK, 1.2), (100, SALT, 1.4)):
        c.path(f.pts(x, bell(x, 31.7, width(size, 31.7))), color=color, width=wide)
    half = width(20, 31.7) / 2
    c.arrow(f(31.7 - half, 0.5), f(31.7 + half, 0.5), both=True, color=MARK, width=0.8)
    for y, words, color, size in ((0.93, "100 nm", SALT, 100), (0.68, "20 nm", MARK, 20), (0.34, "10 nm", POTASH, 10)):
        edge = 31.7 + width(size, 31.7) / 2 * math.sqrt(-math.log(y) / math.log(2))
        c.segment(f(edge, y), f(32.55, y), color="muted", width=0.5)
        c.text(f(32.55, y), words, pos="right", gap=3, color=color)


@figure("m2-05-two-in-one-powder", size=(FULL, 3.0), kind="graph",
        alt="Above, a pattern with nine peaks from 20 to 60 degrees. Below, two cards with upright lines. The card of sodium chloride "
            "explains five of the peaks and the card of potassium chloride the other four.")
def two(c):
    page(c, FULL, 3.0)
    a = lines("NaCl", 20, 60, measured=True)
    b = lines("KCl", 20, 60, measured=True)
    f = frame(c, (2.3, 4.2, 12.1, 7.1), 20, 60, range(20, 61, 10), numbers=False, axis=False)
    draw(c, f, a + b, "ink", wide=0.45)
    c.text((0.0, 5.2), "the powder", pos="right", gap=0)
    for y, rows, color, words in ((2.35, a, SALT, "card NaCl"), (0.75, b, POTASH, "card KCl")):
        g = frame(c, (2.3, y, 12.1, y + 1.25), 20, 60, range(20, 61, 10), numbers=y < 1, axis=y < 1)
        sticks(c, g, rows, color, width=1.8)
        for _, at, _s in rows:
            c.segment(g(at, 1.05), (g(at, 0)[0], 4.2), color=color, width=0.4, dash="dashed")
        c.text((0.0, y + 0.5), words, pos="right", gap=0, color=color)


# quartz, record 9013321 of the Crystallography Open Database: edges in angstrom and one silicon, one oxygen, six moves
QA, QC = 4.913437, 5.405118
MOVES = (lambda x, y, z: (x, y, z), lambda x, y, z: (y, x, -z), lambda x, y, z: (-y, x - y, 2 / 3 + z),
         lambda x, y, z: (-x, -x + y, 2 / 3 - z), lambda x, y, z: (-x + y, -x, 1 / 3 + z), lambda x, y, z: (x - y, -y, 1 / 3 - z))


def quartz(top):
    """The computed lines of quartz up to an angle: (numbers, angle, strength)."""
    atoms = []
    for ion, p in (("Si", (0.47, 0.0, 0.66667)), ("O", (0.4146, 0.2678, 0.78543))):
        places = {tuple(round(v % 1, 3) % 1 for v in m(*p)) for m in MOVES}
        assert len(places) == (3 if ion == "Si" else 6), places
        atoms += [(ion, q) for q in sorted(places)]
    out = {}
    for h in range(-6, 7):
        for k in range(-6, 7):
            for m in range(-6, 7):
                q = 4 / 3 * (h * h + h * k + k * k) / QA ** 2 + m * m / QC ** 2
                s = math.sqrt(q) / 2
                if not 0 < data.RAY * s < math.sin(math.radians(top / 2)):
                    continue
                re = sum(data.scatter(i, s) * math.cos(2 * math.pi * (h * x + k * y + m * z)) for i, (x, y, z) in atoms)
                im = sum(data.scatter(i, s) * math.sin(2 * math.pi * (h * x + k * y + m * z)) for i, (x, y, z) in atoms)
                t = math.asin(data.RAY * s)
                name = tuple(sorted((abs(h), abs(k), abs(h + k)))[:2]) + (abs(m),)
                was = out.get(round(q, 6), (name, 0, 0))
                out[round(q, 6)] = (name, 2 * math.degrees(t), was[2] + (re * re + im * im) * (1 + math.cos(2 * t) ** 2) / (math.sin(t) ** 2 * math.cos(t)))
    big = max(v[2] for v in out.values())
    return [(n, at, 100 * s / big) for n, at, s in (out[q] for q in sorted(out)) if s / big > 1e-3]


HUMP = angle(2 * math.pi / 1.53 * 100)                              # 1.53 per angstrom, silica glass (Benmore and others 2021)
assert round(HUMP, 1) == 21.6


@figure("m2-05-glass-has-a-hump", size=(FULL, 2.7), kind="graph",
        alt="Above, the computed pattern of quartz with a strong peak at 26.6 degrees and many smaller ones. Below, a wide hump with its top "
            "at 21.6 degrees for silica glass, drawn as a sketch.")
def glass(c):
    page(c, FULL, 2.7)
    f = frame(c, (2.4, 3.55, 12.1, 6.4), 15, 60, range(20, 61, 10), numbers=False, axis=False)
    draw(c, f, [r for r in quartz(60) if r[1] > 15], SALT)
    c.text((0.0, 4.7), "quartz", pos="right", gap=0, color=SALT)
    g = frame(c, (2.4, 0.75, 12.1, 3.0), 15, 60, range(20, 61, 10))
    x = np.linspace(15, 60, 400)
    y = 0.62 * bell(x, HUMP, 9) + 0.12 + 0.1 * bell(x, 38, 22)
    c.path([g(15, 0), *g.pts(x, y), g(60, 0)], color=None, closed=True, fill=tint(GOLD, 0.6))
    c.path(g.pts(x, y), color="ink", width=1.0)
    c.text((0.0, 1.9), "silica glass", pos="right", gap=0)
    c.text(g(45, 0.42), "sketch", pos="center", color="mutedtext")


@figure("m2-05-what-a-pattern-cannot-say", size=(FULL, 2.0), panels=4, share=False, kind="drawing",
        alt="Four small panels. A high peak with a small one lost in the noise. A shape and its mirror image. A large disc, a small disc and a "
            "dot for iodine, oxygen and hydrogen. Peaks that stand on a wide hump.")
def hidden(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, 3.2, 0, 3.2)
    r = np.random.default_rng(3)
    x = np.linspace(0.1, 3.1, 260)
    y = 0.45 + 2.4 * bell(x, 1.0, 0.22) + 0.05 * bell(x, 2.2, 0.16) + r.normal(0, 0.045, 260)
    a.path(np.stack([x, y], axis=1), color=SALT, width=0.7)
    a.circle((2.2, 0.5), 0.38, color=WRONG, width=0.9, dash="dashed")
    a.caption = "a trace"
    for s, x0 in ((1, 1.45), (-1, 1.75)):
        b.polygon([(x0 - s * u, v) for u, v in ((0, 0.7), (1.0, 0.7), (1.0, 1.15), (0.5, 1.15), (0.5, 2.5), (0, 2.5))], fill=tint(MARK, 0.7), color="ink")
    b.segment((1.6, 0.4), (1.6, 2.8), color="muted", width=0.6, dash="dashed")
    b.caption = "left or right"
    for px, n, words in ((0.95, 53, "I"), (2.2, 8, "O"), (2.85, 1, "H")):
        q = 0.85 * n / 53
        d.circle((px, 1.7), max(q, 0.016), fill=tint(MARK, 0.5), color="ink", width=0.5)
        d.text((px, 0.55), words, pos="center")
    d.caption = "light atoms"
    y = 0.4 + 0.75 * bell(x, 1.1, 1.3) + 1.5 * bell(x, 1.5, 0.1) + 0.8 * bell(x, 2.3, 0.1)
    e.path(np.stack([x, y], axis=1), color=SALT, width=0.9)
    e.path(np.stack([x, 0.4 + 0.75 * bell(x, 1.1, 1.3)], axis=1), color=WRONG, width=0.9, dash="dashed")
    e.caption = "a glass"


@figure("m2-05-a-record-with-notes", size=(FULL, 2.9), kind="drawing",
        alt="A record of sodium chloride with six lines, group, edge, places, filled share, error and source. An arrow leads from each line "
            "to a question that a reader asks.")
def record(c):
    page(c, FULL, 2.9)
    c.rounded_rect(0.1, 0.3, 6.9, 7.0, 0.15, fill=tint(GOLD, 0.88), color="ink", width=0.7)
    rows = (("group", "$F m\\bar{3}m$", "which cell and which planes?"),
            ("edge", "5.6401 \\AA, at 25 $^\\circ$C", "at which temperature?"),
            ("places", "Na 0 0 0, Cl ½ ½ ½", "found, or fixed by the group?"),
            ("filled share", "not given", "is each place full?"),
            ("error", "not given", "how many digits hold?"),
            ("source", "Am. Mineral. 89 (2004) 204", "who measured, and how?"))
    for i, (a, b, q) in enumerate(rows):
        y = 6.45 - 1.1 * i
        c.text((0.3, y), a, pos="right", gap=0, color="mutedtext")
        c.text((2.35, y), b, pos="right", gap=0, color=WRONG if "not" in b else "ink")
        c.arrow((8.0, y), (7.05, y), color=MARK, width=0.9)
        c.text((8.1, y), q, pos="right", gap=0, color=MARK)


@figure("m2-05-one-cell-three-years", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="The edge of the cell of sodium chloride in publications from 1923 to 2004. It begins at 562.7 pm in 1923, lies between 563.7 and "
            "564.1 pm until 1948, and is 564.02 pm in 1953 and 564.01 pm in 2004.")
def years(c):
    f = ph.Frame(c, (1920, 2010), (562.5, 564.5), box=(0, 0, 9.0, 4.9))
    f.axes("", "a", "", "pm", xticks=range(1920, 2011, 20), yticks=[562.5, 563.0, 563.5, 564.0, 564.5],
           yticklabels=["562.5", "563.0", "563.5", "564.0", "564.5"], over=0.2)
    c.text(f(1965, 562.5) + (0, -0.85), "year", pos="center")
    with open(os.path.join(HERE, "..", "..", "data", "M2", "powder-lines", "extract", "edges-of-salt.csv"), newline="", encoding="utf-8") as h:
        for r in csv.DictReader(h):
            c.point(f(int(r["year"]), 100 * float(r["edge_angstrom"])), color=SALT, r=2.4)
    c.text(f(1923, 562.7), "1923", pos="right", gap=6, size="footnotesize")
    c.text(f(1953, 564.02), "1953", pos="above right", gap=5, size="footnotesize")
    c.text(f(2004, 564.01), "2004", pos="above", gap=6, size="footnotesize")


@figure("m2-05-error-a-spectrum", size=(FULL, 2.1), panels=2, share=False, kind="drawing",
        alt="The same pattern twice. On the left the words, the spectrum of salt, are struck out. On the right stand the words, the powder "
            "pattern of salt, and under it, one wavelength, many angles.")
def wrong(a, b):
    for c, words, under, color in ((a, "the spectrum of salt", "Which wavelengths does it hold?", WRONG), (b, "the powder pattern of salt", "One wavelength, many angles.", MARK)):
        c.view(0, 6.4, -0.95, 4.0)
        c.text((3.2, 3.6), words, pos="center", color=color)
        f = frame(c, (0.4, 0.75, 5.3, 2.9), 20, 60, range(20, 61, 20))
        draw(c, f, lines("NaCl", 20, 60), SALT)
        c.text((3.2, -0.6), under, pos="center")
    a.segment((1.2, 3.58), (5.2, 3.58), color=WRONG, width=1.2)


@figure("m2-05-problem-unknown-cube", size=(FULL, 1.9), kind="graph",
        alt="Eight measured lines of a metal at 40.3, 58.3, 73.2, 87.0, 100.6, 114.9, 131.2 and 153.6 degrees, without numbers.")
def unknown(c):
    page(c, FULL, 1.9)
    f = frame(c, (0.4, 0.75, 11.9, 3.9), 30, 160, range(40, 161, 20))
    rows = lines("W", 30, 160, measured=True)
    sticks(c, f, rows, MARK, width=2)
    for _, at, s in rows:
        c.text(f(at, math.sqrt(s / 100)), rf"{at:.1f}$^\circ$", pos="above", gap=2, size="footnotesize")


@figure("m2-05-problem-mixture", size=(FULL, 2.0), kind="graph",
        alt="A pattern with peaks at 23.3, 27.0, 28.3, 38.6, 45.5, 47.0, 47.7, 55.5 and 55.8 degrees.")
def mixture(c):
    page(c, FULL, 2.0)
    f = frame(c, (0.4, 0.75, 11.9, 4.1), 20, 58, range(20, 58, 5))
    rows = lines("KBr", 20, 58, measured=True) + lines("CaF2", 20, 58, measured=True)
    draw(c, f, rows, MARK, wide=0.35)
    for at, s, pos in ((23.3, 24, 0), (27.0, 100, -0.6), (28.3, 94, 0.6), (38.6, 57, 0), (45.5, 7, -0.4), (47.0, 100, -0.3), (47.7, 17, 1.0), (55.8, 31, 0)):
        c.text((f(at + pos, 0)[0], f(at, math.sqrt(s / 100))[1]), rf"{at:.1f}$^\circ$", pos="above", gap=2, size="footnotesize")


STRIPS = ("NaCl", "KCl", "KBr", "CaF2", "CsCl", "Si")


@figure("m2-05-strips-to-lay", size=(FULL, 3.55), kind="graph",
        alt="Seven strips with one scale from 20 to 60 degrees. Six carry the measured lines of sodium chloride, potassium chloride, potassium "
            "bromide, calcium fluoride, caesium chloride and silicon. The seventh, with a question mark, is a mixture of two of them.")
def strips(c):
    page(c, FULL, 3.55)
    label = {"CaF2": "CaF$_2$"}
    for i, s in enumerate((*STRIPS, "?")):
        y = 7.85 - 1.18 * i
        c.polygon([(1.55, y - 0.12), (12.45, y - 0.12), (12.45, y + 0.98), (1.55, y + 0.98)], color="muted", width=0.5, fill=tint(GOLD, 0.8) if s == "?" else None)
        f = frame(c, (2.0, y, 12.0, y + 0.95), 20, 60, range(20, 61, 10), numbers=i == 6, axis=False)
        rows = lines("NaCl", 20, 60, True) + lines("CsCl", 20, 60, True) if s == "?" else lines(s, 20, 60, True)
        sticks(c, f, rows, "ink", width=1.5)
        c.text((0.0, y + 0.4), "mixture" if s == "?" else label.get(s, s), pos="right", gap=0)
    c.label((0.0, 0.32), r"2\theta\,/\,{}^\circ", pos="right", gap=0, size="footnotesize")


@figure("m2-05-summary-reading", size=(FULL, 0.98), kind="drawing",
        alt="Six boxes in a chain: angle, distance, numbers, cell, strength, doubt. Under each box stands what the reader does there.")
def summary(c):
    c.view(0, 13.46, 1.1, 3.5)
    steps = (("angle", "read"), ("distance", "Bragg"), ("numbers", "squares"), ("cell", "last line"), ("strength", "add waves"), ("doubt", "ask"))
    for i, (a, b) in enumerate(steps):
        x = 0.05 + 2.24 * i
        c.rounded_rect(x, 2.1, x + 1.85, 3.3, 0.12, fill=tint(MARK if i < 5 else GOLD, 0.82), color="ink", width=0.7)
        c.text((x + 0.92, 2.7), a, pos="center")
        c.text((x + 0.92, 1.5), b, pos="center", color="mutedtext")
        if i < 5:
            c.arrow((x + 1.88, 2.7), (x + 2.21, 2.7), width=0.9)


