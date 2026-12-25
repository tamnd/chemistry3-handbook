"""Shared by the figures of F6, Chapter 6: atoms as circles with a letter, tables, and the numbers of 1803 to 1819.
All places are in centimetres. The cards, the balance and the strip are those of Chapter 5, and the old page is that of the volume.

    page(c, FULL, 3.0)                              the canvas
    leaf(c, x0, y0, x1, y1, lines, source="...")    an old page with typed lines
    group(c, x, y, ["H", "O"], r=0.3)               atoms that touch each other, in a row, each with its letter
"""

from _f6 import page as leaf
from _f6_05 import (
    CREAM, FULL, GLASS, GREY, INK, METAL, SLIP, SOURCE, STONE, STRUT, TODAY, W, WATER, WIDE, WOOD, balance, box, card, ch, desk, dot, figure, heap,
    math, page, particles, photo, say, sheet, smooth, strip, tint, today, when,
)

# one colour for each element; the letter in the circle says it too
ATOM = {"H": "#9CA3AF", "O": "#DC2626", "N": "#2563EB", "C": "#3B3B3F", "S": "#C9A400", "P": "#C2570C"}

# the six simple weights of the paper of 1803, and the fifteen others: name, printed weight, atoms as we read them
SIMPLE = {"H": 1.0, "N": 4.2, "C": 4.3, "O": 5.5, "P": 7.2, "S": 14.4}
TABLE = (("ammonia", 5.2, "NH"), ("water", 6.5, "HO"), ("phosphuretted hydrogen", 8.2, "PH"), ("nitrous gas", 9.3, "NO"), ("ether", 9.6, "CCH"),
         ("gaseous oxide of carbone", 9.8, "CO"), ("nitrous oxide", 13.7, "NNO"), ("nitric acid", 15.2, "NOO"), ("sulphuretted hydrogen", 15.4, "SH"),
         ("carbonic acid", 15.3, "COO"), ("alcohol", 15.1, "CCOH"), ("sulphureous acid", 19.9, "SO"), ("sulphuric acid", 25.4, "SOO"),
         ("hydrogen from stagnant water", 6.3, "CHH"), ("olefiant gas", 5.3, "CH"))


def total(atoms, oxygen=5.5):
    """The sum of the simple weights of 1803 for a string of letters, with any weight for oxygen."""
    return sum(oxygen if a == "O" else SIMPLE[a] for a in atoms)


assert [n for n, w, a in TABLE if round(total(a), 1) != w] == ["nitrous gas", "nitrous oxide"]
assert [round(total(a), 1) for a in ("NO", "NNO")] == [9.7, 13.9]

# the table of 1819: specific heat with water as 1, weight of the atom with oxygen as 1
HEAT = {"bismuth": (0.0288, 13.30), "lead": (0.0293, 12.95), "gold": (0.0298, 12.43), "platinum": (0.0314, 11.16), "tin": (0.0514, 7.35),
        "silver": (0.0557, 6.75), "zinc": (0.0927, 4.03), "tellurium": (0.0912, 4.03), "copper": (0.0949, 3.957), "nickel": (0.1035, 3.69),
        "iron": (0.1100, 3.392), "cobalt": (0.1498, 2.46), "sulfur": (0.1880, 2.011)}

# the list of 1814, with oxygen as 100, and the weights of today
B1814 = {"carbon": 75.1, "sulfur": 201.00, "platinum": 1206.7, "copper": 806.48, "iron": 693.64, "zinc": 806.45, "lead": 2597.4, "mercury": 2531.62,
         "silver": 2688.17, "potassium": 978.0, "gold": 2483.8, "cobalt": 732.61, "nickel": 733.8, "tellurium": 806.48}
NOW = {"carbon": 12.011, "sulfur": 32.06, "platinum": 195.08, "copper": 63.546, "iron": 55.845, "zinc": 65.38, "lead": 207.2, "mercury": 200.59,
       "silver": 107.87, "potassium": 39.098, "gold": 196.97, "cobalt": 58.933, "nickel": 58.693, "tellurium": 127.60}


def ball(c, x, y, name, r=0.3, words=None, size="footnotesize"):
    """One atom: a circle in the colour of the element with its letter, or with other words in it."""
    c.circle((x, y), r, n=48, color=ATOM[name], fill=tint(ATOM[name], 0.72), width=1.2)
    if words != "":
        say(c, x, y, words or name, size=size)


def group(c, x, y, names, r=0.3, words=None, size="footnotesize"):
    """Atoms in a row that touch each other, with the middle of the row at (x, y)."""
    x0 = x - r * (len(names) - 1)
    for k, name in enumerate(names):
        ball(c, x0 + 2 * r * k, y, name, r, (words or names)[k], size)


def half(c, x, y, name, r=0.2, side=1):
    """Half a particle: side 1 is the right half, -1 the left one."""
    arc = [(x + side * r * math.sin(math.pi * k / 24), y + r * math.cos(math.pi * k / 24)) for k in range(25)]
    c.polygon(arc, color=ATOM[name], fill=tint(ATOM[name], 0.5), width=1.1)


def grid(c, xs, ys, rows, head=None, size="footnotesize", lead=0.4, colours=None, ground=None):
    """A table: xs are the left edges of the columns and the right end, ys the edges of the rows from the top down with the top
    first. rows holds lists of words; a word can be a list of lines, and a pair (words, colour) has its own colour."""
    all_rows = ([head] if head else []) + list(rows)
    for k, row in enumerate(all_rows):
        a, b, top = ys[k], ys[k + 1], bool(head) and k == 0
        if top or k % 2 == 0:
            box(c, xs[0], b, xs[-1], a, tint(ground or SOURCE, 0.85) if top else tint(GREY, 0.94), None)
        for q, cell in enumerate(row):
            ink = (colours or {}).get(q, INK)
            if isinstance(cell, tuple):
                cell, ink = cell
            lines = [cell] if isinstance(cell, str) else cell
            words = [rf"\textbf{{{w}}}" for w in lines] if top else lines
            say(c, xs[q] + 0.15, (a + b) / 2 + lead * (len(lines) - 1) / 2, words, pos="right", size=size, lead=lead, color=INK if top else ink)
    for y in (ys[0], ys[-1]):
        c.segment((xs[0], y), (xs[-1], y), color=GREY, width=0.8)


def rows(top, step, n):
    """The edges of n rows from the top down."""
    return [top - k * step for k in range(n + 1)]


def tidy(x, digits=1):
    """A number without a point when it is whole."""
    return f"{x:.0f}" if abs(x - round(x)) < 1e-9 else f"{x:.{digits}f}"


__all__ = ["ATOM", "B1814", "CREAM", "FULL", "GLASS", "GREY", "HEAT", "INK", "METAL", "NOW", "SIMPLE", "SLIP", "SOURCE", "STONE", "STRUT", "TABLE",
           "TODAY", "W", "WATER", "WIDE", "WOOD", "balance", "ball", "box", "card", "ch", "desk", "dot", "figure", "grid", "group", "half", "heap",
           "leaf", "math", "page", "particles", "photo", "rows", "say", "sheet", "smooth", "strip", "tidy", "tint", "today", "total", "when"]
