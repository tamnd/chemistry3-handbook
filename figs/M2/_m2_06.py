"""Shared by the figures of M2, Chapter 6: the constant C, sums over layers of ions, the Tosi-Fumi numbers of sodium
chloride, and small pictures of ions. A plus ion is small and warm, a minus ion is large and cool.
"""

import math

from chb.figlib import physics as ph
from chb.figlib import tint

PLUS, MINUS, MARK, WRONG, GOLD = "#B45309", "#1D4ED8", "#0F6868", "#BE123C", "#F5C518"
C = 138935.0                                              # kJ pm/mol, two charges of one unit
MADELUNG = {"NaCl": 1.74756, "CsCl": 1.76267, "ZnS": 1.63806}
R0 = 282.0                                                # pm, sodium chloride at 25 degrees C
EV = 96.485                                               # kJ/mol for one eV

# Tosi and Fumi, as printed by Zykova-Timan and colleagues (2005): push A exp(-b r), clouds -C/r^6 - D/r^8, in eV and angstrom
PUSH = {"pp": 424.097, "mm": 3488.998, "pm": 1256.31}
FALL = 3.1545
SIX = {"pp": 1.05, "mm": 72.5, "pm": 7.0}
EIGHT = {"pp": 0.499, "mm": 145.427, "pm": 8.676}


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def ion(c, p, plus, r=0.42, mark=True, faint=False):
    """One ion: plus small and warm, minus large and cool. r is the radius of the minus ion."""
    color = PLUS if plus else MINUS
    size = r * (0.62 if plus else 1.0)
    c.circle(p, size, fill=tint(color, 0.9 if faint else 0.62), color="muted" if faint else color, width=0.7)
    if mark:
        c.label(p, "+" if plus else "-", pos="center", gap=0, size="footnotesize", color="muted" if faint else "ink")


def block(c, x0, y0, nx, ny, step=0.95, r=0.42, first=True, mark=True):
    """A flat piece of the pattern of salt, nx by ny ions, with the first ion at (x0, y0)."""
    for i in range(nx):
        for j in range(ny):
            ion(c, (x0 + i * step, y0 + j * step), (i + j) % 2 == (0 if first else 1), r, mark)


def benson(top):
    """The terms (s, value) of the fast sum for sodium chloride with s = i^2 + j^2 up to top."""
    rows = {}
    for i in range(1, top, 2):
        for j in range(1, top, 2):
            s = i * i + j * j
            if s <= top:
                rows[s] = rows.get(s, 0) + 12 * math.pi / math.cosh(math.pi / 2 * math.sqrt(s)) ** 2
    return sorted(rows.items())


def cubes(n):
    """The sum over a cube of n shells about one ion, with the ions on the skin counted by their share."""
    total = 0.0
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            for k in range(-n, n + 1):
                if i or j or k:
                    w = 0.5 ** ((abs(i) == n) + (abs(j) == n) + (abs(k) == n))
                    total -= w * (-1) ** (i + j + k) / math.sqrt(i * i + j * j + k * k)
    return total


def field(x, y, h, top=31):
    """The potential of a flat layer of salt at the height h over the place (x, y), all in steps r0; a plus ion is at (0, 0)."""
    s = 0.0
    for i in range(-top, top + 1, 2):
        for j in range(-top, top + 1, 2):
            k = math.pi * math.hypot(i, j)
            s += 2 * math.pi / k * math.cos(math.pi * i * x) * math.cos(math.pi * j * y) * math.exp(-k * h)
    return s


def halves(shift=0.0, gap=0.0, layers=6, reach=8):
    """Push, clouds and pull between two halves of salt, in kJ for one mole of ions of the face. shift goes along a row and
    gap opens the cut, both in steps r0."""
    push = clouds = pull = 0.0
    r = R0 / 100
    for m in range(1, 2 * layers):
        w = min(m, 2 * layers - m)
        h = m + gap
        for i in range(-reach, reach + 1):
            for j in range(-reach, reach + 1):
                d = r * math.sqrt((i + shift) ** 2 + j * j + h * h)
                for key, part in ([("pm", 1.0)] if (i + j + m) % 2 else [("pp", 0.5), ("mm", 0.5)]):
                    push += w * part * PUSH[key] * math.exp(-FALL * d) * EV
                    clouds -= w * part * (SIX[key] / d**6 + EIGHT[key] / d**8) * EV
        pull += w * (-1) ** m * field(shift, 0, h, 15) * C / R0
    return push, clouds, pull


def bars(c, p, rows, scale, w=0.95, step=1.55):
    """Bars that hang from each other: each row (value, colour, words) starts where the last one ended. Gives the tops."""
    x, level, ends = p[0], 0.0, []
    for value, color, words in rows:
        a, b = p[1] + scale * level, p[1] + scale * (level + value)
        c.path([(x, a), (x + w, a), (x + w, b), (x, b)], color=color, width=0.8, closed=True, fill=tint(color, 0.65))
        c.text((x + w / 2, p[1] + 0.12), words, pos="above", gap=2, color=color)
        level += value
        ends.append((x, p[1] + scale * level))
        x += step
    return ends


def plot(c, xr, yr, box):
    """A frame of figlib in a box of the page."""
    return ph.Frame(c, xr, yr, box=box)
