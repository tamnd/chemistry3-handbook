"""Shared by the figures of F5, Chapter 1: characters in boxes, code on a grid, and the pile of lists.

The drawings do not take their numbers from the Go program. `steps` reads a formula in Python with the six rules of the
chapter, and `mass` adds the weights of elements.yaml, so that a picture and a listing are two ways to the same answer.
"""

import functools
import os
import re

import yaml
from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint

from chb.figlib import FILL

FINE = "footnotesize"
PITCH = 0.19                                               # cm for one character of code
TEX = {"{": r"\{", "}": r"\}", "%": r"\%", "_": r"\_", "#": r"\#", "$": r"\$", "&": r"\&", "\\": r"\textbackslash{}",
       '"': r"\char34{}", "'": r"\char39{}", "-": r"\char45{}", "^": r"\char94{}", "~": r"\char126{}"}
PAPER = "#F6F4EE"
PIECE = re.compile(r"[A-Z][a-z]?|\d+|.")


@functools.cache
def weights():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "..", "..", "elements.yaml"), encoding="utf-8") as f:
        text = f.read()
    return {s: float(w) for s, w in re.findall(r'\n  symbol: "?([A-Za-z]+)"?\n(?:(?!\n- number).)*?abridged: "([0-9.]+)"', text, re.S)}


def mass(atoms):
    return sum(weights()[s] * n for s, n in atoms.items())


def cut(text):
    """The pieces of a formula: symbols, numbers, and single signs for the rest."""
    return PIECE.findall(text)


def steps(text):
    """The pile of one group after each step, as (what was read, [list, list, ...]) with the lowest list first. The first
    state has read nothing."""
    pile, out, pieces, i = [{}], [("", [{}])], cut(text), 0
    while i < len(pieces):
        piece, n = pieces[i], 1
        i += 1
        if piece != "(" and i < len(pieces) and pieces[i].isdigit():
            n = int(pieces[i])
            i += 1
        if piece == "(":
            pile.append({})
        elif piece == ")":
            top = pile.pop()
            for s, k in top.items():
                pile[-1][s] = pile[-1].get(s, 0) + n * k
        else:
            pile[-1][piece] = pile[-1].get(piece, 0) + n
        out.append((piece + (str(n) if n > 1 else ""), [dict(x) for x in pile]))
    return out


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


def words_of(atoms):
    return r"\ ".join(rf"\mathrm{{{s}}}\,{n}" for s, n in atoms.items())


def plate(c, x, y, atoms, width=2.6, color=RAW, size="", words=None):
    """One list as a saucer seen from the side: the content stands in it. (x, y) is the middle of its foot."""
    w = width / 2
    c.path([(x - w, y + 0.62), (x - 0.62 * w, y + 0.06), (x + 0.62 * w, y + 0.06), (x + w, y + 0.62)], closed=True, color=color,
           width=1.3, fill=tint(color, 0.86))
    if words is not None or not atoms:
        c.text((x, y + 0.36), STRUT + (words or "empty"), size=FINE, color=RAW)
    else:
        c.label((x, y + 0.36), words_of(atoms), pos="center", size=size)


def pile(c, x, y, lists, width=2.6, step=0.78, size="", tops=CHOSEN):
    """The lists of a state on top of each other, the lowest at the bottom."""
    for k, atoms in enumerate(lists):
        plate(c, x, y + step * k, atoms, width, color=tops if k == len(lists) - 1 else RAW, size=size)
    c.segment((x - width / 2 - 0.05, y), (x + width / 2 + 0.05, y), color="ink", width=1.2)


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


assert steps("Al2(SO4)3")[-1][1] == [{"Al": 2, "S": 3, "O": 12}] and round(mass({"Al": 2, "S": 3, "O": 12}), 3) == 342.132
assert round(mass({"Cu": 1, "S": 1, "O": 9, "H": 10}), 3) == 249.677

__all__ = ["BAD", "CHOSEN", "FINE", "GOOD", "LOST", "PAPER", "PITCH", "RAW", "STRUT", "card", "code", "cross", "cut", "lines", "mass",
           "page", "pile", "plate", "row", "steps", "strip", "tick", "tint", "tt", "weights", "words_of"]
