"""Shared by the figures of F5, Chapter 8: a list of steps, three ways to follow it, the day of the air, and axes with powers of ten.

The drawings do not take their numbers from the Go programs. The list is read and followed here once more in Python. The long runs use
another method (Radau IIA, three stages, order five), so a picture and a listing are two ways to one answer.
"""

import functools
import math
from pathlib import Path

import numpy as np
from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint
from chb.figlib import FILL

FINE = "footnotesize"
PITCH = 0.19                                               # cm for one character of code
MINUS = "\N{MINUS SIGN}"
TEX = {"{": r"\{", "}": r"\}", "%": r"\%", "_": r"\_", "#": r"\#", "$": r"\$", "&": r"\&", "\\": r"\textbackslash{}",
       '"': r"\char34{}", "'": r"\char39{}", "-": r"\char45{}", "^": r"\char94{}", "~": r"\char126{}", "*": r"\char42{}"}
SUB_A, SUB_B, SUB_C, SUB_D = CHOSEN, LOST, GOOD, "#7C3AED"
ROOT = Path(__file__).resolve().parents[2]


# A list of steps.
class Net:
    """Names, the particles that each step takes, the changes, the constants and the three numbers of a step with light."""

    def __init__(self, lines):
        self.names, self.left, sides, self.k, self.sun = [], [], [], [], []
        for line in lines:
            step, constant = line.split(" ; ")
            pair = [self.places(side) for side in step.split(" -> ")]
            words = constant.split()
            self.left.append(pair[0])
            sides.append(pair)
            self.sun.append([float(w) for w in words[1:]] if words[0] == "sun" else None)
            self.k.append(0.0 if words[0] == "sun" else float(words[0]))
        self.nu = np.zeros((len(sides), len(self.names)))
        for j, (takes, gives) in enumerate(sides):
            for i in takes:
                self.nu[j, i] -= 1
            for i in gives:
                self.nu[j, i] += 1
        self.k = np.array(self.k)

    def places(self, side):
        out = []
        for part in side.split(" + "):
            words = part.split()
            n, name = (int(words[0]), words[1]) if len(words) == 2 else (1, words[0])
            if name not in self.names:
                self.names.append(name)
            out += [self.names.index(name)] * n
        return out

    def rates(self, c, k=None):
        r = np.array(self.k if k is None else k, float)
        for j, places in enumerate(self.left):
            for i in places:
                r[j] *= c[i]
        return r

    def slopes(self, c, k=None):
        return self.nu.T @ self.rates(c, k)

    def bends(self, c, k=None):
        k = self.k if k is None else k
        d = np.zeros((len(k), len(c)))
        for j, places in enumerate(self.left):
            for p, m in enumerate(places):
                d[j, m] += k[j] * math.prod(c[i] for q, i in enumerate(places) if q != p)
        return self.nu.T @ d

    def light(self, high):
        k = self.k.copy()
        for j, s in enumerate(self.sun):
            if s and high > 1e-9:
                k[j] = s[0] * high ** s[1] * math.exp(-s[2] / high)
        return k

    # One step of each method.
    def beginning(self, c, h):
        return c + h * self.slopes(c)

    def middle(self, c, h):
        first = self.slopes(c)
        return c + h * (first + self.slopes(c + h * first)) / 2

    def end(self, c, h):
        x = c.copy()
        for _ in range(60):
            d = np.linalg.solve(np.eye(len(c)) - h * self.bends(x), c + h * self.slopes(x) - x)
            x = x + d
            if np.all(np.abs(d) <= 1e-12 * np.abs(x) + 1e-25):
                break
        return x

    def exact(self, c, h, k=None):
        """One long step of order five. It is used for all lines that a figure calls right."""
        k = self.k if k is None else k
        n = len(c)
        z = np.zeros(3 * n)
        m = np.eye(3 * n) - h * np.kron(STAGES, self.bends(c, k))
        for _ in range(15):
            w = z.reshape(3, n)
            miss = (h * STAGES @ np.array([self.slopes(c + v, k) for v in w])).reshape(-1) - z
            d = np.linalg.solve(m, miss)
            z = z + d
            if np.max(np.abs(d) / np.tile(1e-9 * np.max(np.abs(c)) + np.abs(c), 3)) < 1e-12:
                break
        return c + z.reshape(3, n)[2]

    def run(self, c, times):
        """The right values at growing times; the first of them is where c belongs."""
        rows = [np.array(c, float)]
        for a, b in zip(times[:-1], times[1:]):
            rows.append(self.exact(rows[-1], b - a))
        return np.array(rows)


S6 = math.sqrt(6)
STAGES = np.array([[(88 - 7 * S6) / 360, (296 - 169 * S6) / 1800, (-2 + 3 * S6) / 225],
                   [(296 + 169 * S6) / 1800, (88 + 7 * S6) / 360, (-2 - 3 * S6) / 225], [(16 - S6) / 36, (16 + S6) / 36, 1 / 9]])

THREE = Net(("A -> B ; 0.04", "2 B -> B + C ; 3e7", "B + C -> A + C ; 1e4"))
ONE = np.array([1.0, 0.0, 0.0])
# Table E of the plan, and two more times.
RIGHT = {0.4: (0.985172114, 3.38639538e-5, 0.0147940222), 40.0: (0.715827069, 9.18553476e-6, 0.284163746), 4e5: (0.00493827452, 1.98499409e-8, 0.995061706)}


def stretched(a, b, n):
    """0 and then n times from a to b, each longer than the one before by the same factor."""
    return np.concatenate([[0.0], np.geomspace(a, b, n)])


@functools.lru_cache(None)
def long_run(until=4e5, n=600):
    t = stretched(1e-6, until, n)
    return t, THREE.run(ONE, t)


def speeds(c, net=THREE):
    """The speeds of the parts of a small push, the largest first, without the zero."""
    v = sorted((abs(x) for x in np.linalg.eigvals(net.bends(np.array(c, float)))), reverse=True)
    return v[0], v[1]


@functools.lru_cache(None)
def plain(h, until, method="beginning"):
    """Times and values of steps of one length. The run ends when B is larger than 1000."""
    c, rows, times = ONE, [ONE], [0.0]
    for k in range(1, round(until / h) + 1):
        c = getattr(THREE, method)(c, h)
        rows.append(c)
        times.append(k * h)
        if not abs(c[1]) < 1e3:
            break
    return np.array(times), np.array(rows)


@functools.lru_cache(None)
def chosen(share, until=4e5, stops=(0.4, 4, 40, 400, 4e3, 4e4, 4e5)):
    """The program of Section 8.4 in Python: the end of each step, its length and the values, and how many steps were refused."""
    c, t, h, done, refused = ONE, 0.0, 1e-9 * stops[0], [], 0
    for stop in (s for s in stops if s <= until):
        while t < stop * (1 - 1e-12):
            g = min(h, stop - t)
            one = THREE.end(c, g)
            two = THREE.end(THREE.end(c, g / 2), g / 2)
            miss = max(1e-6, np.max(np.abs(two - one) / (share * np.abs(two) + share * 1e-6)))
            new = g * min(5, max(0.2, 0.9 / math.sqrt(miss)))
            if miss <= 1:
                c, t = two + (two - one), t + g
                done.append((t, g, c))
                h = new if g == h else max(h, new)
            else:
                refused, h = refused + 1, new
    return done, refused


_t, _y = long_run()
assert all(abs(_y[-1][i] / RIGHT[4e5][i] - 1) < 1e-6 for i in range(3))
assert [round(v) for v in speeds(RIGHT[40.0])] == [3393, 0]

# The air.
AIR = Net([line.strip() for line in (ROOT / "data" / "F5" / "clean-air-24" / "extract" / "steps.txt").read_text().splitlines() if line and line[0] != "#"])
ALL = 2.43e19
START = {"N2": 0.78 * ALL, "O2": 0.21 * ALL, "H2O": 0.01 * ALL, "O3": 30e-9 * ALL, "CO": 100e-9 * ALL, "CH4": 1800e-9 * ALL, "H2": 500e-9 * ALL,
         "HCHO": 0.2e-9 * ALL, "NO2": 0.1e-9 * ALL}


def high(hour):
    """The cosine of the angle between the sun and the point overhead, on 1 July at 45 degrees north."""
    a, b = math.radians(45), math.radians(23.1)
    return math.sin(a) * math.sin(b) - math.cos(a) * math.cos(b) * math.cos(2 * math.pi * hour / 24)


def day(net=AIR, hours=24, piece=300):
    """The hours and the concentrations at the end of each piece of so many seconds. The light is that of the middle of the piece."""
    c = np.array([START.get(n, 0.0) for n in net.names])
    rows, times = [c], [0.0]
    for m in range(round(hours * 3600 / piece)):
        k = net.light(high((m + 0.5) * piece / 3600))
        parts = np.diff(stretched(1e-9, piece, 12)) if m == 0 else [piece]
        for h in parts:
            c = net.exact(c, h, k)
        rows.append(c)
        times.append((m + 1) * piece / 3600)
    return np.array(times), np.array(rows)


@functools.lru_cache(None)
def whole_day():
    return day()


# Drawing.
def tt(words):
    """Words in the type of a machine, as TeX."""
    return STRUT + r"\texttt{" + "".join(TEX.get(ch, ch) for ch in words) + "}"


def row(c, x, y, words, color="ink", size="", pitch=PITCH):
    """Code that begins at x, one character in each cell."""
    for k, ch in enumerate(words):
        if ch != " ":
            c.text((x + (k + 0.5) * pitch, y), tt(ch), color=color, size=size)


def num(v, digits=0):
    s = f"{abs(v):.{digits}f}"
    return (MINUS if v < 0 and float(s) else "") + s


def power(e):
    return "1" if e == 0 else rf"$10^{{{e}}}$"


def marks(values, digits=0):
    return [(v, num(v, digits)) for v in values]


def powers(a, b, step=1):
    return [(10.0**e, power(e)) for e in range(a, b + 1, step)]


def cross(c, x, y, r=0.17, color=BAD):
    c.segment((x - r, y - r), (x + r, y + r), color=color, width=2.0)
    c.segment((x - r, y + r), (x + r, y - r), color=color, width=2.0)


def tick(c, x, y, r=0.17, color=GOOD):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + 1.1 * r, y + r)], color=color, width=2.0)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.18):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=FILL)


def box(c, x0, y0, x1, y1, fill="white", color="ink", width=0.9, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, layer=FILL, **kw)


def say(c, x, y, words, **kw):
    """Words that begin at x."""
    kw.setdefault("pos", "right")
    c.text((x, y), STRUT + words, gap=0, **kw)


def lines(c, x, y, texts, step=0.46, **kw):
    """Lines of words under each other, from the left. (x, y) is the middle of the first one."""
    for k, words in enumerate(texts):
        say(c, x, y - k * step, words, **kw)


def coin(c, x, y, words, color, r=0.36, size="", fill=0.75):
    """A substance: a disc with its name."""
    c.circle((x, y), r, color=color, width=1.2, fill=tint(color, fill))
    c.text((x, y), STRUT + words, size=size)


def table(c, x, y, rows, widths, h=0.6, head=True, colors=None, size=""):
    """A table with its upper left corner at (x, y). colors maps (row, column) to the colour of a cell."""
    total, colors = sum(widths), colors or {}
    for r, cells in enumerate(rows):
        px = x
        for k, (words, w) in enumerate(zip(cells, widths)):
            if (r, k) in colors:
                box(c, px, y - (r + 1) * h, px + w, y - r * h, fill=tint(colors[r, k], 0.82), color=tint(colors[r, k], 0.82), width=0.1)
            c.text((px + w / 2, y - (r + 0.5) * h), STRUT + words, size=size, color=colors.get((r, k), "ink"))
            px += w
        c.segment((x, y - (r + 1) * h), (x + total, y - (r + 1) * h), color="ink" if (r == 0 and head) or r == len(rows) - 1 else "muted", width=1.0 if r in (0, len(rows) - 1) else 0.5)
    c.segment((x, y), (x + total, y), width=1.0)


class Axes:
    """A plot in centimetres: the box from (x0, y0) to (x1, y1) shows the numbers of xr and yr, on request with powers of ten."""

    def __init__(self, c, box, xr, yr, xt=(), yt=(), xlabel="", ylabel="", xlog=False, ylog=False):
        self.c, (self.x0, self.y0, self.x1, self.y1), self.xr, self.yr, self.xlog, self.ylog = c, box, xr, yr, xlog, ylog
        c.arrow((self.x0, self.y0), (self.x1 + 0.25, self.y0), width=1.0)
        c.arrow((self.x0, self.y0), (self.x0, self.y1 + 0.25), width=1.0)
        for v, words in xt:
            x = self(v, yr[0])[0]
            c.segment((x, self.y0), (x, self.y0 - 0.1), width=0.9)
            c.text((x, self.y0 - 0.34), STRUT + words, size=FINE)
        for v, words in yt:
            y = self(xr[0], v)[1]
            c.segment((self.x0, y), (self.x0 - 0.1, y), width=0.9)
            c.text((self.x0 - 0.18, y), STRUT + words, pos="left", gap=0, size=FINE)
        if xlabel:
            c.text(((self.x0 + self.x1) / 2, self.y0 - 0.8), STRUT + xlabel, size=FINE)
        if ylabel:
            c.text((self.x0 + 0.15, self.y1 + 0.32), STRUT + ylabel, pos="right", gap=0, size=FINE)

    @staticmethod
    def share(v, r, log):
        return (math.log10(v) - math.log10(r[0])) / (math.log10(r[1]) - math.log10(r[0])) if log else (v - r[0]) / (r[1] - r[0])

    def __call__(self, x, y):
        return self.x0 + self.share(x, self.xr, self.xlog) * (self.x1 - self.x0), self.y0 + self.share(y, self.yr, self.ylog) * (self.y1 - self.y0)

    def line(self, xs, ys, **kw):
        """A line through the points inside the box. A point outside ends it at the edge."""
        kw.setdefault("color", CHOSEN)
        kw.setdefault("width", 1.8)
        part = []
        for x, y in zip(xs, ys):
            ok = (x >= self.xr[0] * (1 - 1e-9) or not self.xlog) and (y > 0 or not self.ylog) and x <= self.xr[1] * (1 + 1e-9)
            inside = ok and self.yr[0] <= y <= self.yr[1] and x >= self.xr[0]
            if inside:
                part.append(self(x, y))
                continue
            if part and ok:
                a, b = part[-1], self(x, y)
                edge = self.y1 if y > self.yr[1] else self.y0
                if b[1] != a[1]:
                    f = (edge - a[1]) / (b[1] - a[1])
                    part.append((a[0] + f * (b[0] - a[0]), edge))
            if len(part) > 1:
                self.c.path(part, **kw)
            part = []
        if len(part) > 1:
            self.c.path(part, **kw)

    def dot(self, x, y, color=CHOSEN, r=0.07, open_=False):
        self.c.circle(self(x, y), r, color=color, width=1.2, fill="white" if open_ else color)


__all__ = [
    "AIR", "ALL", "BAD", "CHOSEN", "FILL", "FINE", "GOOD", "LOST", "MINUS", "ONE", "PITCH", "RAW", "RIGHT", "START", "STRUT", "SUB_A", "SUB_B", "SUB_C", "SUB_D",
    "THREE", "Axes", "Net", "box", "card", "chosen", "coin", "cross", "day", "high", "lines", "long_run", "marks", "math", "np", "num", "page", "plain", "power",
    "powers", "row", "say", "speeds", "stretched", "table", "tick", "tint", "tt", "whole_day",
]
