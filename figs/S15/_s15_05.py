"""Shared by the figures of S15, Chapter 5: a slip from a laboratory, a dish with a powder, the bars of shares, a scale, and the masses of
the wall table. All lengths are in centimetres on the page, after page()."""

from pathlib import Path

import yaml
from _s15 import GREY, STRUT, pocket_scale

from chb.figlib import FILL, elements, tint

WALL = {"H": 1.008, "C": 12.01, "N": 14.01, "O": 16.00, "Na": 22.99, "Mg": 24.31, "Al": 26.98, "P": 30.97, "S": 32.06, "Cl": 35.45,
        "Ca": 40.08, "Fe": 55.85, "Cu": 63.55}      # the numbers on the tiles, four digits
_ROWS = {r["symbol"]: r for r in yaml.safe_load((Path(__file__).resolve().parents[2] / "elements.yaml").read_text(encoding="utf-8"))}
for _s, _m in WALL.items():
    assert abs(float(_ROWS[_s]["weight"]["abridged"]) - _m) < 0.0005 * _m, _s
PAPER = "#FFFDF5"


def molar(atoms):
    """The molar mass of a formula, given as {"H": 2, "O": 1}."""
    return sum(WALL[s] * n for s, n in atoms.items())


def shares(atoms):
    """The percent of the mass for each element of a formula, not rounded."""
    return {s: 100 * WALL[s] * n / molar(atoms) for s, n in atoms.items()}


def slip_of(atoms):
    """The rows of the slip of a formula: [("H", "11.2"), ("O", "88.8")]."""
    return [(s, f"{p:.1f}") for s, p in shares(atoms).items()]


def hue(symbol, k=0.45):
    """The colour of an element, made light."""
    return tint("#" + elements.element(symbol).fill, k)


# ------------------------------------------------------------------------------------------------------------------ things
def slip(c, x, y, rows, w=2.5, head="", step=0.5):
    """A slip of paper with the middle of its upper edge at (x, y): one line for each element with its percent. Gives the y of its foot."""
    h = step * (len(rows) + (1 if head else 0)) + 0.36
    k = 0.34                                      # the folded corner
    c.path([(x - w / 2, y), (x + w / 2 - k, y), (x + w / 2, y - k), (x + w / 2, y - h), (x - w / 2, y - h)], closed=True, width=0.9, fill=PAPER)
    c.path([(x + w / 2 - k, y), (x + w / 2 - k, y - k), (x + w / 2, y - k)], width=0.6)
    v = y - 0.18 - step / 2
    if head:
        c.text((x - 0.1, v), STRUT + head, color="mutedtext")
        v -= step
    for s, p in rows:
        c.label((x - 0.28 * w, v), rf"\strut\mathrm{{{s}}}", pos="center")
        c.text((x + 0.16 * w, v), STRUT + rf"{p}\,\%", pos="center")
        v -= step
    return y - h


def dish(c, x, y, w=2.6, heap=0.75, colour="#9CA3AF", k=0.8):
    """A flat dish with a heap of powder, the middle of its foot at (x, y). Gives the height of the heap."""
    if heap:
        pts = [(x + 0.37 * w * u, y + 0.2 + heap * (1 - abs(u) ** 1.7)) for u in [i / 12 - 1 for i in range(25)]]
        c.path(pts, closed=True, width=0.7, fill=tint(colour, k))
        for u, v in ((-0.5, 0.3), (-0.2, 0.6), (0.1, 0.3), (0.32, 0.5), (0.02, 0.8), (-0.28, 0.25), (0.5, 0.25)):
            c.circle((x + u * 0.37 * w, y + 0.2 + v * heap), 0.022, n=8, color=None, fill="muted")
    c.path([(x - w / 2, y + 0.42), (x - 0.4 * w, y), (x + 0.4 * w, y), (x + w / 2, y + 0.42), (x + 0.46 * w, y + 0.42), (x + 0.385 * w, y + 0.12),
            (x - 0.385 * w, y + 0.12), (x - 0.46 * w, y + 0.42)], closed=True, width=0.9, fill=tint("ink", 0.85))
    return y + 0.2 + heap


def crystals(c, x, y, w=2.0, colour="#1D6FB8", k=0.5, n=5):
    """Some clear crystals side by side, with the middle of their foot at (x, y)."""
    a = w / n
    for i in range(n):
        u, h = x - w / 2 + a * i, 0.42 + 0.16 * ((i * 2) % 3)
        c.path([(u, y), (u + 0.92 * a, y), (u + a, y + 0.6 * h), (u + 0.62 * a, y + h), (u + 0.1 * a, y + 0.75 * h)], closed=True, width=0.7,
               fill=tint(colour, k))
        c.path([(u + 0.62 * a, y + h), (u + 0.55 * a, y + 0.35 * h), (u + 0.92 * a, y)], width=0.4)
        c.path([(u + 0.55 * a, y + 0.35 * h), (u + 0.1 * a, y + 0.75 * h)], width=0.4)


def powder(c, x, y, w=2.0, h=0.7, colour="#9CA3AF", k=0.82):
    """A heap of powder with the middle of its foot at (x, y)."""
    c.path([(x + w / 2 * u, y + h * (1 - abs(u) ** 1.7)) for u in [i / 12 - 1 for i in range(25)]], closed=True, width=0.7, fill=tint(colour, k))
    for u, v in ((-0.5, 0.25), (-0.2, 0.55), (0.1, 0.25), (0.3, 0.5), (0.55, 0.2), (0.02, 0.78), (-0.28, 0.2)):
        c.circle((x + u * w / 2, y + v * h), 0.022, n=8, color=None, fill="muted")


def shares_bar(c, x, y, length, parts, h=0.7):
    """A bar cut into shares, with its lower left corner at (x, y). parts is a list of (part of one, words, fill). Words that do not fit
    stand over their part. Gives the x of the cuts."""
    total, cuts, u = sum(p for p, _, _ in parts), [x], x
    assert abs(total - 1) < 0.002, total
    for p, words, fill in parts:
        w = p / total * length
        c.path([(u, y), (u + w, y), (u + w, y + h), (u, y + h)], closed=True, width=0.9, fill=fill)
        if words and 0.155 * len(words.replace("\\,", "").replace("\\%", "%").replace("$", "").replace("\\mathrm", "")) + 0.1 < w:
            c.text((u + w / 2, y + h / 2), STRUT + words, pos="center")
        elif words:
            c.text((max(u + w / 2, x + 0.5), y + h + 0.05), STRUT + words, pos="above", gap=1)
        u += w
        cuts.append(u)
    return cuts


def scale(c, x, y, words, w=2.8, name=""):
    """A pocket scale, and a line of words under it. Gives the height of its pan."""
    if name:
        c.text((x, y - 0.32), STRUT + name)
    return pocket_scale(c, x, y, words, w)


def words(c, x, y, lines, step=0.42, **how):
    """Lines of text under each other, the first at the height y."""
    for k, t in enumerate([lines] if isinstance(lines, str) else lines):
        c.text((x, y - step * k), STRUT + t, **how)


def ball(c, x, y, symbol, r=0.27, show="symbol", charge=0):
    """An atom with its symbol; hydrogen is a little smaller."""
    elements.atom(c, (x, y), symbol, r=0.82 * r if symbol == "H" else r, show=show, charge=charge)


def hundred(c, x, y, a, fills):
    """A square of 100 small squares with its lower left corner at (x, y) and the edge a: one small square is 1 g. fills is a list of
    (grams, colour), from the lower left square on, row by row."""
    s, g = a / 10, 0.0
    for grams, colour in fills:
        end = g + grams
        while g < end - 1e-9:
            row, col = int(g + 1e-9) // 10, g - 10 * (int(g + 1e-9) // 10)
            stop = min(end, 10.0 * (row + 1))
            c.path([(x + s * col, y + s * row), (x + s * (col + stop - g), y + s * row), (x + s * (col + stop - g), y + s * (row + 1)),
                    (x + s * col, y + s * (row + 1))], closed=True, color=None, fill=colour, layer=FILL)
            g = stop
    for i in range(1, 10):
        c.segment((x + s * i, y), (x + s * i, y + a), color="muted", width=0.35)
        c.segment((x, y + s * i), (x + a, y + s * i), color="muted", width=0.35)
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, width=0.9)


def axes(c, X, Y, xs, ys, xname, yname, xform=str, yform=str, xend=None, yend=None, grid=True):
    """The axes of a graph with their grid. X and Y turn a value into cm on the page, xs and ys are the marks."""
    x1, y1 = xend or xs[-1], yend or ys[-1]
    for v in xs:
        if grid:
            c.segment((X(v), Y(ys[0])), (X(v), Y(y1)), color="light", width=0.5)
        c.text((X(v), Y(ys[0]) - 0.1), xform(v), pos="below", gap=1)
    for v in ys:
        if grid:
            c.segment((X(xs[0]), Y(v)), (X(x1), Y(v)), color="light", width=0.5)
        c.text((X(xs[0]) - 0.1, Y(v)), yform(v), pos="left", gap=1)
    c.arrow((X(xs[0]), Y(ys[0])), (X(x1) + 0.3, Y(ys[0])), width=1.0)
    c.arrow((X(xs[0]), Y(ys[0])), (X(xs[0]), Y(y1) + 0.3), width=1.0)
    c.text(((X(xs[0]) + X(x1)) / 2, Y(ys[0]) - 0.78), STRUT + xname)
    c.text((X(xs[0]) - 0.15, Y(y1) + 0.55), STRUT + yname, pos="right", gap=0)


__all__ = ["GREY", "STRUT", "WALL", "axes", "ball", "crystals", "dish", "hue", "hundred", "molar", "powder", "scale", "shares", "shares_bar", "slip",
           "slip_of", "words"]
