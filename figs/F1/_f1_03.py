"""Shared by the figures of F1, Chapter 3: tables of atoms from the formulas, row steps with fractions, and the drawing of a table.

Each equation of a figure goes through `check`, which counts the atoms and the charge.
"""

from fractions import Fraction

from chb.figlib import tint
from chb.figlib import chem as ch
from chb.figlib.particles import split_charge

# The colours of the chapter. All have 4:1 or more on white.
BLUE = "#4C7391"         # what goes in
GREEN = "#0F6868"        # what fits, and a free number
RED = "#B3471B"          # the thing to look at: an excess, a step
VIOLET = "#5B3E8C"       # the third thing
PURPLE = "#8E2B7E"       # permanganate in water


# ------------------------------------------------------------------------------- the algebra
def table(species, rows):
    """The atom table: a row for each element of `rows` ("q" is the charge) and a column for each species."""
    out = []
    for e in rows:
        out.append([split_charge(s)[1] if e == "q" else (0 if s == "e-" else ch.atoms_of(s)[e]) for s in species])
    have = set().union(*(set(ch.atoms_of(s)) for s in species if s != "e-"))
    assert have <= set(rows), have
    return out


def excess(A, nu):
    """The table times the column: the excess of each row."""
    return [sum(a * n for a, n in zip(row, nu, strict=True)) for row in A]


def check(species, nu, rows):
    """Stop when the column does not balance."""
    assert not any(excess(table(species, rows), nu)), (species, nu)
    return nu


def reduced(A):
    """The table in its last form, with a 1 in front of each row that says something, and the columns of these ones."""
    A = [[Fraction(x) for x in r] for r in A]
    pivots = []
    for col in range(len(A[0])):
        r = len(pivots)
        k = next((i for i in range(r, len(A)) if A[i][col]), None)
        if k is None:
            continue
        A[r], A[k] = A[k], A[r]
        A[r] = [x / A[r][col] for x in A[r]]
        A = [row if i == r else [x - row[col] * y for x, y in zip(row, A[r], strict=True)] for i, row in enumerate(A)]
        pivots.append(col)
        if len(pivots) == len(A):
            break
    return A, pivots


def rank(A):
    return len(reduced(A)[1])


# ------------------------------------------------------------------------------- the drawing
def number(x):
    """A whole number or a fraction as TeX."""
    if isinstance(x, str):
        return x
    x = Fraction(x)
    if x.denominator == 1:
        return str(x.numerator)
    return ("-" if x < 0 else "") + rf"\tfrac{{{abs(x.numerator)}}}{{{x.denominator}}}"


def grid(c, at, A, dx=0.95, dy=0.75, heads=None, names=None, shade=None, ink=None, brackets=True, gap=0.45, head_gap=0.8, size=None):
    """A table of numbers with its first number at `at`. shade: {(i, j): colour} for the ground of a cell. Returns the
    function from (i, j) to the place of a number."""
    x0, y0 = at

    def p(i, j):
        return (x0 + dx * j, y0 - dy * i)
    kw = {"size": size} if size else {}
    for (i, j), col in (shade or {}).items():
        x, y = p(i, j)
        c.polygon([(x - dx / 2, y - dy / 2), (x + dx / 2, y - dy / 2), (x + dx / 2, y + dy / 2), (x - dx / 2, y + dy / 2)],
                  fill=tint(col, 0.78), color="none", width=0)
    for i, row in enumerate(A):
        for j, a in enumerate(row):
            c.label(p(i, j), number(a), pos="center", color=(ink or {}).get((i, j), "ink"), **kw)
        if names:
            c.label((x0 - gap - 0.3, p(i, 0)[1]), names[i], pos="left", gap=0, **kw)
    for j, h in enumerate(heads or []):
        c.label((p(0, j)[0], y0 + head_gap), h, pos="center", **kw)
    if brackets:
        top, low = y0 + dy / 2, p(len(A) - 1, 0)[1] - dy / 2
        for s, x in ((1, x0 - gap - 0.1), (-1, p(0, len(A[0]) - 1)[0] + gap + 0.1)):
            c.path([(x + 0.15 * s, top), (x, top), (x, low), (x + 0.15 * s, low)], width=1.1)
    return p


# ------------------------------------------------------------------------------- molecules that the kit does not have
SHAPES = {
    "C3H8": [("C", -0.68, -0.15), ("C", 0, 0.2), ("C", 0.68, -0.15), ("H", -1.32, 0.05), ("H", -0.88, -0.78), ("H", -0.45, -0.85),
             ("H", -0.2, 0.85), ("H", 0.2, 0.85), ("H", 1.32, 0.05), ("H", 0.88, -0.78), ("H", 0.45, -0.85)],
    "H2O2": [("O", -0.39, 0), ("O", 0.39, 0), ("H", -0.72, 0.58), ("H", 0.72, -0.58)],
}

# ------------------------------------------------------------------------------- the reactions of the text
FLAME = ("C3H8", "O2", "CO2", "H2O")
CHO = ("C", "H", "O")
PROPANE = table(FLAME, CHO)
assert PROPANE == [[3, 0, 1, 0], [8, 0, 0, 2], [0, 2, 2, 1]]
check(FLAME, (-1, -5, 3, 4), CHO)
assert excess(PROPANE, (-1, -4, 3, 4)) == [0, 0, 2]

BOTTLE = ("KMnO4", "H2O2", "H2SO4", "K2SO4", "MnSO4", "O2", "H2O")
KMSHO = ("K", "Mn", "S", "H", "O")
FAMILY = {k: check(BOTTLE, (-2, -k, -3, 1, 2, (k + 5) // 2, k + 3), KMSHO) for k in (1, 3, 5, 7)}
assert [v[5] for v in FAMILY.values()] == [3, 4, 5, 6]

COPPER = ("Al", "Cu^2+", "Al^3+", "Cu")
check(COPPER, (-2, -3, 2, 3), ("Al", "Cu", "q"))
assert excess(table(COPPER, ("Al", "Cu", "q")), (-1, -1, 1, 1)) == [0, 0, 1]
