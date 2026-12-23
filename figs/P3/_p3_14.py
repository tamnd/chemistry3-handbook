"""Shared by the figures of P3, Chapter 14: the lines of the map from the table of the report, atoms as balls, and steps of energy.

Every line of the map is for 1 mol of O2, in kJ. A metal has the same colour in every figure of the chapter. The step that goes up
is brown, the step that pays is blue, and the sum has the colour of the Gibbs energy.
"""

import csv
import math
import os
import re

from _p3 import GIBBS, GREY, STRUT, page
from _p3_numbers import R
from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UP, PAY, SUM = "#B45309", "#1D4ED8", GIBBS
OXYGEN, CARBON, METAL = "#BE123C", "#374151", "#2F6690"
COLOUR = {"Cu2O": "#B45309", "PbO": "#6B7280", "Fe2O3": "#BE123C", "Fe0.947O": "#9F1239", "SnO2": "#0F6868", "ZnO": "#1D4ED8", "Al2O3": "#86198F",
          "MgO": "#3F6212", "CO": "#111827", "CO2": "#111827", "H2O(g)": "#2F6690"}
CE = {"Fe0.947O": r"\ce{Fe_{0.947}O}", "H2O(g)": r"\ce{H2O}"}
HOLDS = {"Cu2O": 2, "PbO": 2, "Fe2O3": 2 / 3, "Fe0.947O": 2, "SnO2": 1, "ZnO": 2, "Al2O3": 2 / 3, "MgO": 2, "CO": 2, "CO2": 1, "H2O(g)": 2}
BOILS = {"ZnO": 1180, "MgO": 1366}          # K, where the metal of the oxide boils at 1 bar and its line bends


def _read():
    lines = {name: {} for name in HOLDS}
    with open(os.path.join(ROOT, "data/P3/oxides/extract/oxides.csv"), encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            if row["substance"] in HOLDS:
                lines[row["substance"]].setdefault(float(row["T_K"]), HOLDS[row["substance"]] * float(row["dfG_kJ_per_mol"]))
    for name, kink in BOILS.items():
        t = [x for x in sorted(lines[name]) if x > kink][:2]
        a, b = lines[name][t[0]], lines[name][t[1]]
        lines[name][float(kink)] = a + (b - a) * (kink - t[0]) / (t[1] - t[0])
    return {name: sorted(points.items()) for name, points in lines.items()}


LINES = _read()


def gibbs(name, kelvin):
    """The height of a line in kJ for 1 mol of O2: a straight piece between two rows of the table, and the last piece drawn on."""
    points = LINES[name]
    k = next((i for i, (t, _) in enumerate(points) if t >= kelvin), len(points) - 1)
    (t0, g0), (t1, g1) = points[max(k - 1, 0)], points[max(k, 1)]
    return g0 + (g1 - g0) * (kelvin - t0) / (t1 - t0)


def burning_co(kelvin):
    """2 CO + O2 = 2 CO2."""
    return 2 * gibbs("CO2", kelvin) - gibbs("CO", kelvin)


def coal(kelvin):
    """The lower one of the two lines of carbon."""
    return min(gibbs("CO", kelvin), gibbs("CO2", kelvin))


def crossing(f, g, low, high):
    """The temperature between low and high at which f and g are equal."""
    sign = f(low) - g(low)
    if sign * (f(high) - g(high)) > 0:
        raise ValueError("the two lines do not cross here")
    for _ in range(60):
        middle = (low + high) / 2
        low, high = (middle, high) if sign * (f(middle) - g(middle)) > 0 else (low, middle)
    return (low + high) / 2


def needs(carrier, kelvin):
    """The least share of CO or H2 at which a gas takes the oxygen of wüstite; carrier is the line of the burning gas."""
    k = math.exp(-500 * (carrier(kelvin) - gibbs("Fe0.947O", kelvin)) / (R * kelvin))
    return 1 / (1 + k)


def coal_gives(kelvin):
    """The share of CO in a gas of 1 bar over hot coal: C + CO2 = 2 CO."""
    k = math.exp(-1000 * (gibbs("CO", kelvin) - gibbs("CO2", kelvin)) / (R * kelvin))
    return (-k + math.sqrt(k * k + 4 * k)) / 2


def log_k(energy, kelvin):
    """The decimal logarithm of a constant from a standard Gibbs energy in kJ/mol."""
    return -1000 * energy / (R * kelvin * math.log(10))


assert all(abs(gibbs(n, 1000) - g) < 0.06 for n, g in (("SnO2", -367.3), ("CO", -399.8), ("ZnO", -495.4), ("Al2O3", -907.7)))
assert abs(crossing(lambda t: gibbs("SnO2", t), coal, 700, 1000) - 865) < 1.5


def _formula(m):
    """The words between the braces of \\ce as math: 2CO2 gives 2 CO with a low 2."""
    out = []
    for part in m.group(1).split(" "):
        if part in ("->", "+"):
            out.append(r"\to" if part == "->" else "+")
            continue
        number, rest = re.fullmatch(r"((?:\d+/)?\d*)(.*)", part).groups()
        rest = re.sub(r"([+-])$", r"^{\1}", rest)
        rest = re.sub(r"_\{([^}]*)\}", r"_\1", rest)
        rest = re.sub(r"_([\d.]+)|(?<=[A-Za-z)])(\d+)", lambda n: "_{" + (n.group(1) or n.group(2)) + "}", rest)
        out.append(number + (r"\," if number else "") + r"\mathrm{" + rest + "}")
    return " ".join(out)


def tex(text):
    """Chemical formulas for the words of a figure, written as in the text of the book."""
    return re.sub(r"\\ce\{((?:[^{}]|\{[^{}]*\})*)\}", _formula, text)


def name(oxide):
    return tex("$" + CE.get(oxide, r"\ce{" + oxide + "}") + "$")


def ball(c, p, colour, r=0.17, letter=""):
    """One atom or one molecule as a round thing."""
    c.circle(p, r, fill=tint(colour, 0.45), color=colour, width=0.7)
    if letter:
        c.text(p, letter, size="footnotesize")


def o2(c, p, r=0.15, turn=0.0):
    dx, dy = r * 0.85 * math.cos(turn), r * 0.85 * math.sin(turn)
    ball(c, (p[0] - dx, p[1] - dy), OXYGEN, r)
    ball(c, (p[0] + dx, p[1] + dy), OXYGEN, r)


def co(c, p, r=0.15, turn=0.0):
    dx, dy = r * 0.85 * math.cos(turn), r * 0.85 * math.sin(turn)
    ball(c, (p[0] - dx, p[1] - dy), CARBON, r)
    ball(c, (p[0] + dx, p[1] + dy), OXYGEN, r)


def co2(c, p, r=0.15, turn=0.0):
    dx, dy = r * 1.7 * math.cos(turn), r * 1.7 * math.sin(turn)
    ball(c, (p[0] - dx, p[1] - dy), OXYGEN, r)
    ball(c, (p[0] + dx, p[1] + dy), OXYGEN, r)
    ball(c, p, CARBON, r)


def solid(c, p, rows, colours, r=0.15):
    """Atoms in rows from the lower left corner p. rows are words; each letter has its colour in colours, and a space is empty."""
    for j, word in enumerate(rows):
        for i, s in enumerate(word):
            if s != " ":
                ball(c, (p[0] + 2 * r * i, p[1] + 2 * r * j), colours[s], r)


def words(c, p, rows, pos="center", colour="ink", size="", gap=0.42):
    """Some lines of words, one below the other, with their middle at p."""
    rows = [rows] if isinstance(rows, str) else rows
    for k, t in enumerate(rows):
        c.text((p[0], p[1] + gap * ((len(rows) - 1) / 2 - k)), tex(t) if t.startswith("$") else STRUT + tex(t), pos=pos, color=colour, size=size)


def bow(c, points, colour, width=1.3, dash="solid", arrow="->"):
    """A smooth way through the points, with a head at its end."""
    p = [points[0], *points, points[-1]]
    way = []
    for i in range(1, len(p) - 2):
        for k in range(12 if i < len(p) - 3 else 13):
            t = k / 12
            way.append(tuple(0.5 * (2 * p[i][j] + (p[i + 1][j] - p[i - 1][j]) * t + (2 * p[i - 1][j] - 5 * p[i][j] + 4 * p[i + 1][j] - p[i + 2][j]) * t ** 2
                                    + (3 * p[i][j] - p[i - 1][j] - 3 * p[i + 1][j] + p[i + 2][j]) * t ** 3) for j in (0, 1)))
    c.path(way, color=colour, width=width, dash=dash, arrow=arrow)


def oval(c, p, rx, ry, colour, fill, width=0.8):
    """An ellipse with its axes along the page."""
    c.path([(p[0] + rx * math.cos(k * math.pi / 24), p[1] + ry * math.sin(k * math.pi / 24)) for k in range(48)], closed=True, color=colour, fill=fill, width=width)


def step(c, x, y0, y1, colour, width=2.4):
    """An arrow of energy from the height y0 to the height y1."""
    c.arrow((x, y0), (x, y1), color=colour, width=width)


def level(c, x0, x1, y, text="", pos="right", colour="ink", dash="solid"):
    c.segment((x0, y), (x1, y), color=colour, width=1.2, dash=dash)
    if text:
        words(c, (x1 if pos == "right" else x0, y), text, pos=pos, colour=colour)


def draw_line(c, f, oxide, t0=298.15, t1=1600, width=1.4, dash="solid", colour=None):
    """One line of the map in the frame f, with its bends, up to t1 or to the end of the table. Gives its last point."""
    points = [(t, g) for t, g in LINES[oxide] if t0 < t < t1]
    last = min(t1, LINES[oxide][-1][0])
    way = [(t0, gibbs(oxide, t0)), *points, (last, gibbs(oxide, last))]
    c.path([tuple(f(*p)) for p in way], color=colour or COLOUR[oxide], width=width, dash=dash)
    return tuple(f(last, gibbs(oxide, last)))


def names_right(c, ends, x, gap=0.43, size="", top=99.0):
    """Names in a column at x, each with a thin line from the end of its curve. ends has (point, words, colour)."""
    rows = sorted(ends, key=lambda e: -e[0][1])
    ys = [e[0][1] for e in rows]
    for _ in range(400):                        # push neighbours apart until each has its room
        ys[0] = min(ys[0], top)
        for k in range(len(ys) - 1):
            lack = gap - (ys[k] - ys[k + 1])
            if lack > 1e-6:
                ys[k] += lack / 2
                ys[k + 1] -= lack / 2
    for (point, text, colour), y in zip(rows, ys, strict=True):
        c.path([(point[0] + 0.05, point[1]), (x - 0.12, y)], color=colour, width=0.5)
        words(c, (x - 0.1, y), text, pos="right", colour=colour, size=size)


def tick_list(a, b, by):
    return [a + k * by for k in range(round((b - a) / by) + 1)]


__all__ = [
    "CARBON",
    "COLOUR",
    "FULL",
    "GIBBS",
    "GREY",
    "METAL",
    "OXYGEN",
    "PAY",
    "STRUT",
    "SUM",
    "UP",
    "R",
    "ball",
    "bow",
    "burning_co",
    "co",
    "co2",
    "coal",
    "coal_gives",
    "crossing",
    "draw_line",
    "figure",
    "gibbs",
    "level",
    "log_k",
    "math",
    "name",
    "names_right",
    "needs",
    "o2",
    "oval",
    "page",
    "pl",
    "solid",
    "step",
    "tex",
    "tick_list",
    "tint",
    "words",
]
