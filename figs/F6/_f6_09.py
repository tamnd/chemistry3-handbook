"""Shared by the figures of F6, Chapter 9: the cards with the weights of 1869, the sheet of 1869 as a field of boxes, and words.

    page(c, FULL, 3.0)                    the canvas in centimetres
    card(c, 3, 2, "In")                   the card of indium with its weight of 1869, with its middle at (3, 2)
    empty(c, 3, 2)                        an empty place, grey and dashed
    sheet(c, 0.1, 7.0, look)              the sheet of 1869; look gives the colours of each box

The weights come from data/S13/mendeleev-1871 (the sheet of 1869) and the words on the cards from data/F6/cards-1869.
"""

import csv
import re
from pathlib import Path

from _f6 import CREAM, GREY, INK, SLIP, SOURCE, STRUT, TODAY, WOOD, canvas, chair, dot, strip, tint, today
from _f6 import page as paper

from chb.figlib import FULL, figure

ROOT = Path(__file__).resolve().parents[2]
W = 2.54 * FULL
page = canvas
SOFT = "#D1D5DB"                                        # the line of a card that is not in question


def rows(path):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


CARDS = rows("data/F6/cards-1869/extract/cards.csv")
SHEET = [r | {"symbol": r["symbol"] or ("" if r["doubt"] == "no element" else "Di")}
         for r in rows("data/S13/mendeleev-1871/extract/table-1869.csv")]
WEIGHT = {r["symbol"]: r["mass_1869"] for r in SHEET if r["symbol"]}
M = {s: float(m) for s, m in WEIGHT.items()}
DOUBTED = tuple(r["symbol"] for r in SHEET if r["doubt"] in ("symbol", "mass"))   # seven cards
GAPS = tuple(r["mass_1869"] for r in SHEET if r["doubt"] == "no element")         # four empty places

# the lines of the sheet, from the top down; Ni and Co have one box
LINES = (("", "", "", "Ti", "Zr", "180"), ("", "", "", "V", "Nb", "Ta"), ("", "", "", "Cr", "Mo", "W"), ("", "", "", "Mn", "Rh", "Pt"),
         ("", "", "", "Fe", "Ru", "Ir"), ("", "", "", "Co", "Pd", "Os"), ("H", "", "", "Cu", "Ag", "Hg"), ("", "Be", "Mg", "Zn", "Cd", ""),
         ("", "B", "Al", "68", "U", "Au"), ("", "C", "Si", "70", "Sn", ""), ("", "N", "P", "As", "Sb", "Bi"), ("", "O", "S", "Se", "Te", ""),
         ("", "F", "Cl", "Br", "I", ""), ("Li", "Na", "K", "Rb", "Cs", "Tl"), ("", "", "Ca", "Sr", "Ba", "Pb"), ("", "", "45", "Ce", "", ""),
         ("", "", "Er", "La", "", ""), ("", "", "Y", "Di", "", ""), ("", "", "In", "Th", "", ""))
assert {s for line in LINES for s in line if s} == (set(WEIGHT) - {"Ni"}) | set(GAPS)


def say(c, x, y, words, pos="center", color=INK, size="footnotesize", lead=0.42):
    """Words on one or several lines. words is a string or a list of strings; y is the height of the first line."""
    for k, line in enumerate([words] if isinstance(words, str) else words):
        c.text((x, y - k * lead), STRUT + line, pos=pos, gap=0, color=color, size=size)


def ch(formula):
    """An oxide of one of the cards inside the words of a figure."""
    return r"$\mathrm{" + re.sub(r"(\d+)", r"_{\1}", formula) + "}$"


def box(c, x0, y0, x1, y1, color=GREY, fill="white", width=0.8, dash="solid", r=0.09):
    c.rounded_rect(x0, y0, x1, y1, r, color=color, fill=fill, width=width, dash=dash)


def card(c, x, y, symbol, weight=None, w=1.25, h=1.0, color=GREY, fill="white", width=0.8, corner=False, ink=INK, low="", size="small"):
    """A card with the symbol above and the weight below, with its middle at (x, y). low is one more line. corner is the orange corner
    of a card with a question mark."""
    box(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, fill, width)
    if corner:
        c.polygon([(x + w / 2 - 0.3, y + h / 2), (x + w / 2, y + h / 2), (x + w / 2, y + h / 2 - 0.3)], color=None, fill=SLIP)
    n = 3 if low else 2
    step = h / (n + 0.35)
    top = y + (n - 1) * step / 2
    say(c, x, top, rf"\textbf{{{symbol}}}", color=ink, size=size)
    say(c, x, top - step, WEIGHT[symbol] if weight is None else weight, color=ink)
    if low:
        say(c, x, top - 2 * step, low, color=ink)


def empty(c, x, y, words="?", w=1.25, h=1.0, color=GREY, fill="white", ink=None):
    """An empty place in the table."""
    box(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, color, fill, 1.1, "dashed")
    for k, line in enumerate(words.split("|")):
        n = len(words.split("|"))
        say(c, x, y + (n - 1) * 0.2 - 0.4 * k, line, color=ink or color, size="small")


def sheet(c, x0, top, look, w=1.72, h=0.4, gap=0.1, columns=6):
    """The sheet of 1869 as boxes, one line for each family. look(name) gives (colour of the line, ground, dash) of a box; name is a
    symbol or, for an empty place, its weight. Gives a function: at(line, column) is the middle of a box, both from 0."""
    at = lambda line, column: (x0 + (column + 0.5) * (w + gap), top - (line + 0.5) * (h + 0.06))
    for i, line in enumerate(LINES):
        for j, name in enumerate(line):
            if not name:
                continue
            colour, ground, dash = look(name)
            x, y = at(i, j)
            box(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, colour, ground, 0.6 if colour == SOFT else 1.2, dash, r=0.05)
            say(c, x, y, sheet_words(name), color="mutedtext" if colour == SOFT else INK if colour in (INK, GREY) else colour)
    return at


def sheet_words(name):
    """What stands in one box of the sheet."""
    if name in GAPS:
        return f"? {name}"
    r = next(r for r in SHEET if r["symbol"] == name)
    return f"{'?' if r['doubt'] == 'symbol' else ''}{'Ni, Co' if name == 'Co' else name} {r['mass_1869']}{'?' if r['doubt'] == 'mass' else ''}"


def place(name):
    """The line and the column of a box on the sheet, both from 0."""
    return next((i, line.index(name)) for i, line in enumerate(LINES) if name in line)


__all__ = ["CARDS", "CREAM", "DOUBTED", "FULL", "GAPS", "GREY", "INK", "LINES", "M", "ROOT", "SHEET", "SLIP", "SOFT", "SOURCE", "STRUT", "TODAY", "W",
           "WEIGHT", "WOOD", "box", "card", "ch", "chair", "cut_sheet", "dot", "empty", "figure", "page", "paper", "place", "rows", "say", "sheet",
           "sheet_words", "strip", "tint", "today"]


def cut_sheet(c, cards, columns=8, w=1.68, h=2.22):
    """Cards to copy and cut, with one dashed line between two cards. Each has the symbol, the weight of 1869, the oxide with the
    hydrogen, and the words."""
    lines = -(-len(cards) // columns)
    x0, top = 0.01, 4 * h + 0.03
    for i in range(lines + 1):
        n = columns if i < lines else len(cards) - columns * (lines - 1)
        c.segment((x0, top - i * h), (x0 + (n if i else columns) * w, top - i * h), color=GREY, width=0.7, dash="dashed")
    for j in range(columns + 1):
        n = lines if j <= len(cards) - columns * (lines - 1) else lines - 1
        c.segment((x0 + j * w, top), (x0 + j * w, top - n * h), color=GREY, width=0.7, dash="dashed")
    for k, r in enumerate(cards):
        x, y = x0 + (k % columns + 0.5) * w, top - (k // columns + 0.5) * h
        say(c, x, y + 0.77, rf"\textbf{{{r['symbol']}}}", size="normalsize")
        say(c, x, y + 0.3, r["weight_1869"], size="small")
        parts = [ch(r["oxide"])] * bool(r["oxide"]) + [f"H {r['hydrogen']}"] * bool(r["hydrogen"])
        say(c, x, y - 0.14, r"\ \ ".join(parts))
        words = r["word"]
        first, _, last = words.partition(" ")
        say(c, x, y - 0.56, [first, last] if len(words) > 9 else words, color=GREY, lead=0.33)
