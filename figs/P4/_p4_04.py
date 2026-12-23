"""Shared by the figures of P4, Chapter 4: a step in its frame, the table of steps, thick streams, the constants of 1899.

A step has a frame and a number, a sum has neither. A hidden substance is purple. The width of a thick arrow is its rate.
The numbers that the text prints are checked here with an `assert`.
"""

import math
import os
import re

import numpy as np
from _p4 import BACK, FORMED, FORWARD, GREY, HIDDEN, USED, page, tint

from chb.figlib import BACK as UNDER
from chb.figlib import FULL, WIDE
from chb.figlib import particles as pt
from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CM = 2.54
R = 8.314462618

# the balls of two molecules that the library does not know, as a drawing and not as a measurement
SHAPES = {
    "N2O5": [("O", 0, 0.2), ("N", -0.68, -0.18), ("O", -1.36, 0.21), ("O", -0.68, -0.96),
             ("N", 0.68, -0.18), ("O", 1.36, 0.21), ("O", 0.68, -0.96)],
    "NO3": [("N", 0, 0), ("O", 0, 0.78), ("O", -0.675, -0.39), ("O", 0.675, -0.39)],
}


# ------------------------------------------------------------------------------- letters
def term(word):
    """One term of an equation as TeX: "2N2O5" gives 2 N_2O_5."""
    n, body = re.fullmatch(r"(\d*)(.+)", word).groups()
    body = re.sub(r"(?<=[A-Za-z)])(\d+)", r"_{\1}", body).replace("*", "^{*}")
    return (n + r"\," if n else "") + r"\mathrm{" + body + "}"


def ce(line):
    """A line with -> or <=> as TeX."""
    signs = {"->": r"\longrightarrow", "<=>": r"\rightleftharpoons", "+": "+"}
    return " ".join(signs.get(w) or term(w) for w in line.split())


def step(c, x, y, w, h, n, line, side="", color=FORWARD, fill=0.95, tab=None):
    """A step in its frame: the lower left corner, the size, the number, the line, and a word or a constant at the right."""
    c.rounded_rect(x, y, x + w, y + h, 0.12, color=color, fill=tint(color, fill), width=0.9, layer=UNDER)
    if n != "":
        c.circle((x + 0.36, y + h / 2), 0.22, n=36, color=color, width=0.8, fill="white")
        c.text((x + 0.36, y + h / 2), str(n), pos="center", color=color, tick=True)
    left = x + (0.72 if n != "" else 0)
    if side:
        c.label((left + 0.1, y + h / 2), ce(line), pos="right", gap=0)
        c.label((x + w - 0.14, y + h / 2), side, pos="left", gap=0, color=color)
    else:
        c.label(((left + x + w) / 2, y + h / 2), ce(line), pos="center")


def card(c, x0, y0, x1, y1, color="muted", fill="white", r=0.12, width=0.7):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, layer=UNDER)


def lines(c, x, y, *words, step=0.42, pos="right", gap=0, **kw):
    """Some lines of words under each other."""
    for i, w in enumerate(words):
        c.text((x, y - i * step), w, pos=pos, gap=gap, **kw)


# ------------------------------------------------------------------------------- particles
def mol(c, x, y, species, r=0.24, turn=0.0):
    pt.molecule(c, (x, y), species, r=r, turn=turn, show="mark", shapes=SHAPES)


def other(c, x, y, r=0.3):
    """The third particle M: any molecule."""
    c.circle((x, y), r, n=40, width=0.8, color=GREY, fill=tint(GREY, 0.75))
    c.label((x, y), r"\mathrm{M}", pos="center")


def to(c, x0, x1, y, color="ink", width=1.3):
    c.arrow((x0, y), (x1, y), width=width, color=color)


# ------------------------------------------------------------------------------- thick arrows
def stream(c, p, q, w, color, head=0.0):
    """A thick arrow from p to q whose shaft is w cm wide."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    long = math.hypot(*(q - p))
    u = (q - p) / long
    n = np.array([-u[1], u[0]])
    h = head or min(0.5 * long, 0.18 + 0.7 * w)
    b = q - h * u
    k = w / 2 + 0.09 + 0.12 * w
    pts = [p + n * w / 2, b + n * w / 2, b + n * k, q, b - n * k, b - n * w / 2, p - n * w / 2]
    c.path([tuple(v) for v in pts], closed=True, color=color, width=0.5, fill=tint(color, 0.35))


# ------------------------------------------------------------------------------- the table of steps
def table(c, x0, y1, heads, rows, first=1.25, cw=1.7, rh=0.62, top="rate", mark=(), hide=(), colors=None):
    """The table: x0 and y1 are the upper left corner. heads are the rates as TeX, rows are (name as TeX, numbers). mark is a
    set of rows that get a tint, hide a set of rows whose numbers are left out. Gives the middle of a box (row, column)."""
    wide, high = first + cw * len(heads), rh * (len(rows) + 1)
    c.path([(x0, y1), (x0 + wide, y1), (x0 + wide, y1 - rh), (x0, y1 - rh)], closed=True, color=None, fill=tint(FORWARD, 0.88),
           layer=UNDER)
    for i in mark:
        y = y1 - rh * (i + 1)
        c.path([(x0, y), (x0 + wide, y), (x0 + wide, y - rh), (x0, y - rh)], closed=True, color=None, fill=tint("#F59E0B", 0.75),
               layer=UNDER)
    for i in range(len(rows) + 2):
        c.segment((x0, y1 - i * rh), (x0 + wide, y1 - i * rh), color="muted", width=0.9 if i < 2 else 0.4)
    for j in range(len(heads) + 2):
        x = x0 if j == 0 else x0 + first + (j - 1) * cw
        c.segment((x, y1), (x, y1 - high), color="muted", width=0.9 if j < 2 else 0.4)

    def at(i, j):
        return x0 + (first / 2 if j < 0 else first + (j + 0.5) * cw), y1 - (i + 1.5) * rh
    if top:
        c.text(at(-1, -1), top, pos="center", tick=True)
    for j, h in enumerate(heads):
        c.label(at(-1, j), h, pos="center", color=FORWARD)
    for i, (name, numbers) in enumerate(rows):
        c.label(at(i, -1), name, pos="center", color=(colors or {}).get(i, "ink"))
        for j, v in enumerate(numbers):
            if i in hide:
                c.text(at(i, j), "?", pos="center", color="muted")
            elif v:
                c.label(at(i, j), f"{v:+d}", pos="center", color=USED if v < 0 else FORMED)
    return at


def sums(rows, weights):
    """The weighted sum of rows, column by column."""
    return [sum(w * r[1][j] for w, r in zip(weights, rows, strict=True)) for j in range(len(rows[0][1]))]


# ------------------------------------------------------------------------------- curves from a list of steps
def run(rate, start, end, n=4000):
    """Solve dy/dt = rate(y) with the method of Runge and Kutta. Gives the times and the amounts."""
    y, h, out = np.array(start, float), end / n, []
    for i in range(n + 1):
        out.append(y.copy())
        a = np.array(rate(y))
        b = np.array(rate(y + h / 2 * a))
        d = np.array(rate(y + h / 2 * b))
        e = np.array(rate(y + h * d))
        y = y + h / 6 * (a + 2 * b + 2 * d + e)
    return np.linspace(0, end, n + 1), np.array(out)


# ------------------------------------------------------------------------------- the constants of 1899 (bodenstein1899)
T99 = np.array([781, 716, 700, 683, 666, 647, 629, 575, 556], float)                                     # K
FWD = np.array([3.58, 0.375, 0.172, 0.0659, 0.0379, 0.0140, 0.00676, 0.000353, 0.000119])                 # his units
BWD = np.array([0.1059, 0.00670, 0.00310, 0.00137, 0.000588, 0.000230, 0.0000809, 0.00000326, 0.000000942])
SPLIT = np.array([0.2408, 0.2198, 0.2157, 0.2100, 0.2058, 0.2010, 0.1946, 0.1815, 0.1787])
K99 = 4 * (1 - SPLIT) ** 2 / SPLIT ** 2
RATIO = BWD * K99 / FWD
assert abs(K99[2] - 52.9) < 0.1 and abs(K99[3] - 56.6) < 0.1
assert [round(v, 2) for v in RATIO[[0, 1, 2, 3]]] == [1.18, 0.90, 0.95, 1.18]


__all__ = ["BACK", "BWD", "CM", "FORMED", "FORWARD", "FULL", "FWD", "GREY", "HIDDEN", "K99", "R", "RATIO", "SHAPES", "T99",
           "UNDER", "USED", "WIDE", "card", "ce", "lines", "mol", "np", "other", "page", "pl", "pt", "run", "step", "stream",
           "sums", "table", "term", "tint", "to"]
