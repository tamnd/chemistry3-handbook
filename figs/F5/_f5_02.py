"""Shared by the figures of F5, Chapter 2: code on a grid, lamps, plots in centimetres, and a second parser with the eight mistakes.

The drawings do not take their numbers from the Go programs. `parse` reads a formula in Python with a recursion, which is another
way than the pile of the Go parser, and it can make each of the eight mistakes. So a picture and a listing are two ways to one answer.
"""

import math
import re

from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint

from chb.figlib import FILL

FINE = "footnotesize"
PITCH = 0.19                                               # cm for one character of code
TEX = {"{": r"\{", "}": r"\}", "%": r"\%", "_": r"\_", "#": r"\#", "$": r"\$", "&": r"\&", "\\": r"\textbackslash{}",
       '"': r"\char34{}", "'": r"\char39{}", "-": r"\char45{}", "^": r"\char94{}", "~": r"\char126{}"}
PAPER = "#F6F4EE"
WEIGHT = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Na": 22.990, "Al": 26.982, "S": 32.06, "Cl": 35.45, "Ca": 40.078,
          "Fe": 55.845, "Cu": 63.546}

LETTER = {1: "d", 2: "g", 3: "c", 4: "h", 5: "a", 6: "f", 7: "b", 8: "e"}    # the copy of the parser with each mistake
GOODS = ("H2O", "NaCl", "C12H22O11", "Ca(OH)2", "CH3COOH", "CuSO4·5H2O", "Al2(SO4)3")
BADS = ("Water", "Ca(OH2")


def digits(s, mistake):
    k = re.match(r"\d*", s).group()
    return int((k[-1] if mistake == 2 and k else k) or 1), s[len(k):]


def group(s, mistake, depth):
    atoms, last = {}, None
    while s:
        if s[0] == "(":
            inner, s, end = group(s[1:], mistake, depth + 1)
            if s[:1] != ")":
                if mistake != 8:
                    raise ValueError("a bracket is still open")
                return atoms, "", last
            n, s = digits(s[1:], mistake)
            if mistake == 4:
                inner[end] *= n
            for name, count in inner.items():
                atoms[name] = atoms.get(name, 0) + (1 if mistake in (3, 4) else n) * count
        elif s[0] == ")" and depth:
            return atoms, s, last
        else:
            name = re.match(r".[a-z]?", s).group()
            s = s[len(name):]
            name = name[0] if mistake == 1 else name
            if name not in WEIGHT:
                if mistake == 7:
                    continue
                raise ValueError(f"{name} is no element")
            n, s = digits(s, mistake)
            atoms[name] = n if mistake == 5 else atoms.get(name, 0) + n
            last = name
    return atoms, s, last


def parse(text, mistake=0):
    """The atoms of a formula. mistake is 0 for the right parser and 1 to 8 for the copies, in the order of the table."""
    if not text:
        raise ValueError("the formula is empty")
    total = {}
    for part in re.split("[·*]", text):
        n, rest = digits(part, mistake)
        for name, count in group(rest, mistake, 0)[0].items():
            total[name] = total.get(name, 0) + (1 if mistake == 6 else n) * count
    return total


def mass(atoms):
    return sum(WEIGHT[s] * n for s, n in atoms.items())


def is_red(text, mistake):
    """Whether a test with this text shows a red lamp for the copy with this mistake."""
    try:
        atoms = parse(text, mistake)
    except ValueError:
        return text not in BADS
    return text in BADS or atoms != parse(text)


def tt(words):
    """Words in the type of a machine, as TeX."""
    return STRUT + r"\texttt{" + "".join(TEX.get(ch, ch) for ch in words) + "}"


def row(c, x, y, words, color="ink", size="", pitch=PITCH, marks=None):
    """Code that begins at x, one character in each cell. marks gives a colour to single columns, which count from 0."""
    for k, ch in enumerate(words):
        if ch != " ":
            c.text((x + (k + 0.5) * pitch, y), tt(ch), color=(marks or {}).get(k, color), size=size)


def code(c, x, y, lines, width, step=0.5, fill=PAPER, marks=None, edge="muted"):
    """A sheet with lines of code. (x, y) is its upper left corner. marks: {(line, first, last): colour} puts a tint behind
    columns. Gives the lower edge of the sheet."""
    bottom = y - step * len(lines) - 0.24
    c.polygon([(x, bottom), (x + width, bottom), (x + width, y), (x, y)], fill=fill, color=edge, width=0.7, layer=FILL)
    for (k, first, last), colour in (marks or {}).items():
        yy = y - 0.12 - step * (k + 0.5)
        x0 = x + 0.18
        c.polygon([(x0 + first * PITCH, yy - 0.23), (x0 + (last + 1) * PITCH, yy - 0.23), (x0 + (last + 1) * PITCH, yy + 0.23),
                   (x0 + first * PITCH, yy + 0.23)], fill=tint(colour, 0.75), color=None, layer=FILL)
    for k, words in enumerate(lines):
        assert 0.36 + len(words) * PITCH <= width, (words, len(words))
        row(c, x + 0.18, y - 0.12 - step * (k + 0.5), words)
    return bottom


def strip(c, x, y, text, w=0.8, h=0.85, fills=None, inks=None, places=False, size=""):
    """A strip of boxes with one character in each. (x, y) is the lower left corner. Gives the middle of each box."""
    mids = []
    for k, ch in enumerate(text):
        a = x + k * w
        c.polygon([(a, y), (a + w, y), (a + w, y + h), (a, y + h)], fill=(fills or {}).get(k, "white"), color="ink", width=0.9)
        c.text((a + w / 2, y + h / 2), tt(ch), color=(inks or {}).get(k, "ink"), size=size)
        if places:
            c.text((a + w / 2, y - 0.26), STRUT + str(k + 1), size=FINE, color=RAW)
        mids.append((a + w / 2, y + h / 2))
    return mids


def cross(c, x, y, r=0.17, color=BAD):
    c.segment((x - r, y - r), (x + r, y + r), color=color, width=2.0)
    c.segment((x - r, y + r), (x + r, y - r), color=color, width=2.0)


def tick(c, x, y, r=0.17, color=GOOD):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + 1.1 * r, y + r)], color=color, width=2.0)


def card(c, x0, y0, x1, y1, color="muted", fill="white", width=0.9, r=0.18):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=fill, layer=FILL)


def lines(c, x, y, texts, step=0.46, **kw):
    """Lines of words under each other, from the left. (x, y) is the middle of the first one."""
    kw.setdefault("pos", "right")
    for k, words in enumerate(texts):
        c.text((x, y - k * step), STRUT + words, gap=0, **kw)


def lamp(c, x, y, red, r=0.24, word=True):
    """A lamp with its word: green, or RED with a cross in it."""
    colour = BAD if red else GOOD
    c.circle((x, y), r, color=colour, width=1.4, fill=tint(colour, 0.35 if red else 0.65), layer=FILL)
    if red:
        cross(c, x, y, 0.45 * r, color="white")
    if word:
        c.text((x + r + 0.12, y), STRUT + (r"\textbf{RED}" if red else "green"), pos="right", gap=0, color=colour)


class Axes:
    """A plot in centimetres: the box from (x0, y0) to (x1, y1) shows the numbers of xr and yr."""

    def __init__(self, c, box, xr, yr, xt=(), yt=(), xlabel="", ylabel=""):
        self.c, (self.x0, self.y0, self.x1, self.y1), self.xr, self.yr = c, box, xr, yr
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
            c.text(((self.x0 + self.x1) / 2, self.y0 - 0.82), STRUT + xlabel)
        if ylabel:
            c.text((self.x0 + 0.15, self.y1 + 0.3), STRUT + ylabel, pos="right", gap=0)

    def __call__(self, x, y):
        (a, b), (p, q) = self.xr, self.yr
        return self.x0 + (x - a) / (b - a) * (self.x1 - self.x0), self.y0 + (y - p) / (q - p) * (self.y1 - self.y0)

    def line(self, points, **kw):
        kw.setdefault("color", CHOSEN)
        kw.setdefault("width", 1.8)
        self.c.path([self(x, y) for x, y in points], **kw)

    def band(self, lo, hi, color, y=True):
        a, b = (self(self.xr[0], lo), self(self.xr[1], hi)) if y else (self(lo, self.yr[0]), self(hi, self.yr[1]))
        self.c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(color, 0.82), color=None, layer=FILL)

    def dot(self, x, y, color=CHOSEN, r=0.07, open_=False):
        self.c.circle(self(x, y), r, color=color, width=1.2, fill="white" if open_ else color)


# The table of the chapter, once more from this parser: which mistakes each test shows.
MATRIX = {t: tuple(m for m in range(1, 9) if is_red(t, m)) for t in GOODS + BADS}
assert MATRIX == {"H2O": (), "NaCl": (1,), "C12H22O11": (2,), "Ca(OH)2": (1, 3, 4), "CH3COOH": (5,), "CuSO4·5H2O": (1, 6),
                  "Al2(SO4)3": (1, 3, 4), "Water": (7,), "Ca(OH2": (8,)}
assert f"{mass(parse('Ca(OH)2')):.3f} {mass(parse('Ca(OH)2', 4)):.3f}" == "74.092 58.093"

__all__ = ["BAD", "BADS", "CHOSEN", "FINE", "GOOD", "GOODS", "LETTER", "LOST", "MATRIX", "PAPER", "PITCH", "RAW", "STRUT", "Axes", "card",
           "code", "cross", "is_red", "lamp", "lines", "mass", "math", "page", "parse", "row", "strip", "tick", "tint", "tt"]
