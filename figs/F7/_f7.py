"""Shared by the figures of F7: the page in centimetres, one colour for each kind of move, the signs of the elements, and the tables of
characters.

    page(c, WIDE, 2.4)
    mark(c, (1, 1), 3)                                     # the filled triangle of a three-fold axis
    models.molecule(c, mol, turn=30, tilt=20, scale=0.8, at=(4, 3), more=[
        *plane(c, (1, 0, 0), 30, 20, 0.8, (4, 3)), *axis(c, (0, 0, 1), 2, 30, 20, 0.8, (4, 3))])
    table(c, 0.3, 5.0, "C3v")                              # printed from _f7_groups.py, with x, y, z and the d functions

A turn is blue with a filled sign, a mirror is orange with a broken line, the inversion is purple with an open ring, an improper turn
is green with an open sign, and E is grey. The line and the sign repeat each colour, so that a figure reads in grey too. A page that
shows two shades on a cloud shows the signs + and - of a function, and no charges.
"""

import math

import numpy as np
from _f7_groups import CLASS, HEAD, ROWS, held
from chb.figlib import models, tint
from chb.figlib.tikz import text_size

TURN, MIRROR, IMPROPER, INVERSION, SAME = "#1D4ED8", "#B45309", "#0D9488", "#86198F", "#6B7280"
PLUS, MINUS = "#1D4ED8", "#CBD5E1"                    # the dark and the light shade of a cloud, the signs + and -
RIGHT, WRONG = "#15803D", "#BE123C"                    # always with a hook, a cross or a word
STRUT = r"\strut "                                     # keeps the words of a row on one line
DASH = {TURN: "solid", MIRROR: "dashed", IMPROPER: "dash dot", INVERSION: "dotted", SAME: "solid"}


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def colour(move):
    """The colour of a move from its name in _f7_groups.py: E, C3, C2', s(xz), sv, i, S4."""
    return {"E": SAME, "C": TURN, "s": MIRROR, "i": INVERSION, "S": IMPROPER}[move[0]]


def mark(c, at, n, r=0.16, improper=False):
    """The sign of an axis seen from its end: a lens for 2, a triangle for 3, a square for 4 and so on. It is filled for a turn and
    open for an improper turn. n = 1 with improper=True is the open ring of the inversion."""
    x, y = at
    if n == 1:
        c.circle((x, y), 0.7 * r, color=INVERSION, width=1.4, fill="white")
        return
    if n == 2:
        t = np.linspace(-1, 1, 15)
        pts = [(x + 0.5 * r * (1 - s * s), y + r * s) for s in t] + [(x - 0.5 * r * (1 - s * s), y + r * s) for s in t[::-1][1:-1]]
    else:
        start = 90 if n % 2 else 90 + 180 / n
        pts = [(x + r * math.cos(math.radians(start + 360 * k / n)), y + r * math.sin(math.radians(start + 360 * k / n))) for k in range(n)]
    line = IMPROPER if improper else TURN
    c.path(pts, closed=True, color=line, width=1.2, fill="white" if improper else line)


def _spot(p, turn, tilt, scale, at):
    """The place of a point of space on the page and its depth, with the view of chb.figlib.models."""
    where, depth, _ = models._place(np.asarray(p, float), turn, tilt, at, scale)
    return where, depth


def axis(c, way, n, turn=0.0, tilt=0.0, scale=0.55, at=(0.0, 0.0), half=2.0, improper=False, both=False, clear=0.36):
    """An axis through the centre as parts for the `more` of models.molecule, with its sign on the end that way points to, and with
    both=True on the two ends. half is the length of each half in angstroms. The line is cut into pieces, so that a ball hides only
    what is behind it. clear is the radius of the ball at the centre: the line stops there, so that it does not run over the letter of the atom."""
    way = np.asarray(way, float) / np.linalg.norm(way)
    line, out, steps = IMPROPER if improper else TURN, [], 24
    for k in range(steps):
        a, b = (way * half * (2 * j / steps - 1) for j in (k, k + 1))
        (p, z), (q, w) = _spot(a, turn, tilt, scale, at), _spot(b, turn, tilt, scale, at)
        if half * max(abs(2 * k / steps - 1), abs(2 * (k + 1) / steps - 1)) <= clear:
            continue
        if not improper or k % 4 != 3:                                   # an improper axis has gaps
            out.append(((z + w) / 2, lambda p=p, q=q: c.segment(p, q, color=line, width=1.3)))
    for s in (1, -1) if both else (1,):
        p, z = _spot(s * way * (half + 0.16 / scale), turn, tilt, scale, at)
        out.append((z, lambda p=p: mark(c, p, n, improper=improper)))
    return out


def plane(c, normal, turn=0.0, tilt=0.0, scale=0.55, at=(0.0, 0.0), half=1.7, up=(0, 0, 1)):
    """A mirror through the centre as parts for the `more` of models.molecule: a square that one can see through, with a broken edge.
    normal stands at right angles to it. The square is cut into small ones, so that the parts of a molecule in front of it stay in front."""
    n = np.asarray(normal, float) / np.linalg.norm(normal)
    u = np.asarray(up, float)
    if np.linalg.norm(np.cross(u, n)) < 1e-6:
        u = np.array([1.0, 0, 0])
    u = u - n * (u @ n)
    u = u / np.linalg.norm(u)
    v, out, m = np.cross(n, u), [], 8
    at_grid = [[_spot(half * ((2 * i / m - 1) * u + (2 * j / m - 1) * v), turn, tilt, scale, at) for j in range(m + 1)] for i in range(m + 1)]
    for i in range(m):
        for j in range(m):
            corners = [at_grid[i][j], at_grid[i + 1][j], at_grid[i + 1][j + 1], at_grid[i][j + 1]]
            out.append((sum(z for _, z in corners) / 4, lambda pts=[p for p, _ in corners]: c.path(
                pts, closed=True, color=None, fill=tint(MIRROR, 0.6), opacity=0.45)))
    rim = [(i, 0) for i in range(m)] + [(m, j) for j in range(m)] + [(i, m) for i in range(m, 0, -1)] + [(0, j) for j in range(m, 0, -1)]
    for k in range(0, len(rim), 2):                                      # the broken edge: every second piece
        (p, z), (q, w) = (at_grid[i][j] for i, j in (rim[k], rim[(k + 1) % len(rim)]))
        out.append(((z + w) / 2, lambda p=p, q=q: c.segment(p, q, color=MIRROR, width=1.2)))
    return out


def around(c, at, r, start, by, kind=TURN, width=1.4):
    """A bent arrow for a turn in the plane of the page: from the angle start by so many degrees, counter-clockwise when by is positive."""
    x, y = at
    t = np.radians(np.linspace(start, start + by, 30))
    c.path([(x + r * math.cos(a), y + r * math.sin(a)) for a in t], color=kind, width=width, dash=DASH[kind], arrow="->")


def group(name):
    """The name of a group in TeX: C3v gives an upright C with 3v below."""
    return r"\mathrm{" + name[0] + ("_{" + name[1:] + "}" if name[1:] else "") + "}"


def move(name, many=1):
    """A class of moves in TeX: ("C2'", 3) gives 3C_2'."""
    count = str(many) if many > 1 else ""
    if name[0] == "s":
        return count + r"\sigma" + (name[1:] if name[1:2] == "(" else r"_\mathrm{" + name[1:] + "}" if name[1:] else "")
    if len(name) == 1:
        return count + name
    digits = "".join(ch for ch in name[1:] if ch.isdigit())
    return count + name[0] + "_{" + digits + "}" + name[1 + len(digits):]


def row(name, small=False):
    """A row in TeX: T2g gives an upright T with 2g below, and small=True the small letter of an orbital."""
    bare = name.rstrip("'")
    letter = bare[0].lower() if small else bare[0]
    return r"\mathrm{" + letter + ("_{" + bare[1:] + "}" if bare[1:] else "") + name[len(bare):] + "}"


SETS = [("x", "y", "z"), ("R_x", "R_y", "R_z"), ("xy", "xz", "yz"), ("x", "y"), ("R_x", "R_y"), ("z^2", "x^2 - y^2"), ("x^2 - y^2", "xy"), ("xz", "yz")]


def together(names, size):
    """The functions of one row as words. In a row of size 2 or 3 a pair of brackets holds the functions that belong together, because one
    of them alone is no row."""
    out, left = [], list(names)
    for pack in SETS if size > 1 else ():
        if len(pack) == size and set(pack) <= set(left):
            out.append("(" + ", ".join(pack) + ")")
            left = [n for n in left if n not in pack]
    assert size == 1 or not left, (names, size)
    return ", ".join(out + left)


def functions(g, turns=True):
    """The words of the last two columns for each row: x, y, z with the turns, and the d functions, with brackets around a pair or three that
    belong together. A row that no move changes also has the round function: x^2 + y^2, or in a cube the sum of all three squares."""
    out = {}
    for k, (r, names) in enumerate(held(g).items()):
        first = [n for n in names if n in ("x", "y", "z") or (turns and n[0] == "R")]
        second = [n for n in names if n not in ("x", "y", "z") and n[0] != "R"]
        if k == 0:
            second = ["x^2 + y^2", *second] if "z^2" in second else ["x^2 + y^2 + z^2", *second]
        out[r] = (together(first, ROWS[g][r][0]), together(second, ROWS[g][r][0]))
    return out


def table(c, x, y, g, only=None, w=0.95, h=0.56, first=1.15, more=True, turns=True, hidden=(), size=""):
    """The table of characters of the group g with its upper left corner at (x, y). only is a list of rows to show, more=False leaves out
    the functions, and hidden has the pairs (row, column) that show a question mark, as ("E", 2). Gives the right and the lower edge."""
    rows = [r for r in ROWS[g] if only is None or r in only]
    words = functions(g, turns)
    texts = [(words[r][0], words[r][1]) for r in rows]
    wide = [max([text_size(f"${t[k]}$", size or "small")[0] for t in texts if t[k]] + [0.0]) + 0.35 for k in (0, 1)] if more else []
    right = x + first + w * len(HEAD[g]) + sum(wide)
    low = y - h * (len(rows) + 1)
    c.segment((x, y), (right, y), width=1.0)
    c.segment((x, y - h), (right, y - h), width=0.7)
    c.segment((x, low), (right, low), width=1.0)
    c.segment((x + first, y), (x + first, low), color="muted", width=0.5)
    c.label((x + first / 2, y - h / 2), group(g), pos="center", size=size)
    for k, (many, name) in enumerate(HEAD[g]):
        c.label((x + first + (k + 0.5) * w, y - h / 2), move(name, many), pos="center", color=colour(name), size=size)
    if more:
        c.segment((x + first + w * len(HEAD[g]), y), (x + first + w * len(HEAD[g]), low), color="muted", width=0.5)
    for j, r in enumerate(rows):
        at = y - (j + 1.5) * h
        c.label((x + first / 2, at), row(r), pos="center", size=size)
        for k, value in enumerate(ROWS[g][r]):
            c.label((x + first + (k + 0.5) * w, at), "?" if (r, k) in hidden else str(value), pos="center", size=size)
        if more:
            left = x + first + w * len(HEAD[g]) + 0.15
            for k in (0, 1):
                if texts[j][k]:
                    c.label((left + (wide[0] if k else 0), at), texts[j][k], pos="right", gap=0, size=size)
    return right, low


def check():
    assert move("C2'", 3) == "3C_{2}'" and move("s(xz)") == r"\sigma(xz)" and move("sd", 6) == r"6\sigma_\mathrm{d}" and move("i") == "i"
    assert row("T2g") == r"\mathrm{T_{2g}}" and row("A2''") == r"\mathrm{A_{2}''}" and row("E", True) == r"\mathrm{e}"
    assert group("C2v") == r"\mathrm{C_{2v}}" and group("Oh") == r"\mathrm{O_{h}}" and group("O") == r"\mathrm{O}"
    assert functions("C2v")["B1"] == ("x, R_y", "xz") and functions("Oh")["A1g"] == ("", "x^2 + y^2 + z^2")
    assert functions("C3v")["E"] == ("(x, y), (R_x, R_y)", "(x^2 - y^2, xy), (xz, yz)") and functions("Td")["T2"] == ("(x, y, z)", "(xy, xz, yz)")
    for g in HEAD:
        assert set(functions(g)) == set(ROWS[g]) and len(CLASS[g]) == len(HEAD[g])
        assert all(colour(name) in DASH for _, name in HEAD[g])
    print("the colours and the names of F7: checked")


__all__ = ["DASH", "IMPROPER", "INVERSION", "MINUS", "MIRROR", "PLUS", "RIGHT", "SAME", "STRUT", "TURN", "WRONG", "around", "axis", "check",
           "colour", "functions", "group", "mark", "move", "page", "plane", "row", "table", "tint", "together"]

if __name__ == "__main__":
    check()
