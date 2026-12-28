"""A flat crystal with faults, for the figures of M2 Chapters 9 to 14, in centimetres.

    page(c, FULL, 2.6)
    at = layer(c, 1.0, 1.0, 8, 5, 0.9)                             8 columns and 5 rows of Na+ and Cl-, 0.9 cm from place to place
    at = layer(c, 1.0, 1.0, 8, 5, 0.9, faults={(2, 2): None, (4, 2): "Ca2+"}, between={(5.5, 1.5): "Ag+"})
    empty(c, *at(3, 1), "Na+", 0.9)                                an empty place: a ring with a dashed line, as wide as the lost ion
    ion(c, 3.0, 2.0, "Cl-", 0.9, letters=True)                     one ion with its name
    arrow(c, (1, 1), (2, 2))

The place (i, j) is that in column i and row j, counted from 0 at the lower left. A place with an even i + j belongs to the positive ion;
swap=True turns this round. faults changes what sits on a place, between puts an ion beside the places, push moves ions a little.
Positive ions are small and warm, negative ions are large and cool, and each has its sign, so that the colour is never alone.
The sizes are roughly to scale and carry no number.
"""

from chb.figlib import FULL, figure, tint

POS, NEG = "#C2410C", "#1E6091"                        # positive and negative ions
OTHER, OTHERNEG = "#86198F", "#0F766E"                 # foreign ions
GREY, EDGE = "#6B7280", "#4B5563"
RIGHT, WRONG = "#0F6868", "#BE123C"
STRUT = r"\strut "

# name: (letters, charge, half the width as a share of the distance between two places, colour)
IONS = {
    "Na+": ("Na", 1, 0.36, POS), "Ag+": ("Ag", 1, 0.36, POS), "K+": ("K", 1, 0.45, OTHER), "Li+": ("Li", 1, 0.29, POS),
    "Ca2+": ("Ca", 2, 0.36, OTHER), "Sr2+": ("Sr", 2, 0.41, OTHER), "Cd2+": ("Cd", 2, 0.35, OTHER), "Mg2+": ("Mg", 2, 0.33, POS),
    "Fe2+": ("Fe", 2, 0.36, POS), "Fe3+": ("Fe", 3, 0.31, OTHER), "Ni2+": ("Ni", 2, 0.33, POS), "Zr4+": ("Zr", 4, 0.33, POS),
    "Y3+": ("Y", 3, 0.38, OTHER), "Al3+": ("Al", 3, 0.28, OTHER),
    "Cl-": ("Cl", -1, 0.59, NEG), "Br-": ("Br", -1, 0.63, OTHERNEG), "I-": ("I", -1, 0.66, OTHERNEG), "F-": ("F", -1, 0.50, NEG),
    "O2-": ("O", -2, 0.56, NEG), "S2-": ("S", -2, 0.60, NEG),
}
UP = {1: "+", 2: "2+", 3: "3+", 4: "4+", -1: "$-$", -2: r"2$-$"}


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, text, pos="center", colour="ink", gap=0, **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, pos=pos, color=colour, gap=gap, **kw)


def lines(c, x, y, rows, pos="center", colour="ink", line=0.42):
    """Lines of words under each other; the first one has its middle at y."""
    for k, t in enumerate(rows):
        words(c, x, y - k * line, t, pos, colour)


def note(c, x, y, text, pos="left"):
    """What a figure is: ideal, model or invented for this page. Its right end is at (x, y)."""
    c.text((x, y), STRUT + text, pos=pos, color="mutedtext", gap=0)


def ion(c, x, y, name, s, letters=False, sign=True, pale=False, colour=None):
    """One ion with its middle at (x, y). s is the distance between two places. pale draws a ghost, for the place where an ion was or will be."""
    word, charge, share, ink = IONS[name]
    ink = colour or ink
    r = share * s
    c.circle((x, y), r, fill=tint(ink, (0.55 if charge > 0 else 0.80) if not pale else 0.93), color=ink if not pale else tint(ink, 0.5), width=0.9)
    if letters:
        c.text((x, y), "$\\mathrm{" + word + "}$", color="ink")
    elif sign and not pale:
        c.text((x, y), UP[charge], color="ink")


def empty(c, x, y, name, s, width=1.4):
    """An empty place: a ring with a dashed line, as wide as the ion that is not there."""
    _, _, share, ink = IONS[name]
    c.circle((x, y), share * s, fill="white", color=ink, width=width, dash="dashed")


def layer(c, x, y, cols, rows, s, cation="Na+", anion="Cl-", faults=None, between=None, push=None, swap=False, sign=True, letters=(), skip=()):
    """One layer of a crystal of the salt type with the place (0, 0) at (x, y). Gives the function from a place to a point."""
    faults, between, push = faults or {}, between or {}, push or {}

    def at(i, j):
        return x + s * i, y + s * j

    for big in (True, False):                          # the large ions first, so that no small ion is hidden
        for j in range(rows):
            for i in range(cols):
                own = cation if ((i + j) % 2 == 0) != swap else anion
                now = faults.get((i, j), own)
                if (i, j) in skip or (IONS[own][1] < 0) != big:
                    continue
                p, q = at(i, j)
                dx, dy = push.get((i, j), (0, 0))
                if now is None:
                    empty(c, p, q, own, s)
                else:
                    ion(c, p + dx * s, q + dy * s, now, s, letters=(i, j) in letters or now != own, sign=sign)
    for (i, j), name in between.items():
        ion(c, *at(i, j), name, s, letters=(i, j) in letters, sign=sign)
    return at


def arrow(c, a, b, colour="ink", bend=0.0, width=1.4):
    """An arrow from a to b, straight or with a bend to the left of its way."""
    if not bend:
        c.arrow(a, b, color=colour, width=width)
        return
    (x0, y0), (x1, y1) = a, b
    mx, my = (x0 + x1) / 2 - bend * (y1 - y0), (y0 + y1) / 2 + bend * (x1 - x0)
    pts = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * mx + t * t * x1, (1 - t) ** 2 * y0 + 2 * t * (1 - t) * my + t * t * y1) for t in [k / 24 for k in range(25)]]
    c.path(pts[:-1], color=colour, width=width)
    c.arrow(pts[-3], pts[-1], color=colour, width=width)


def cross(c, x, y, r=0.15, colour=WRONG, width=1.8):
    """The mark of a wrong thing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.18, colour=RIGHT, width=1.9):
    """The mark of a right thing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


def table(c, x, y, widths, rows, line=0.6, inks=None, lefts=(0,)):
    """A table with its upper left corner at (x, y). "+" is the mark of a right thing and "-" that of a wrong one. The columns of lefts stand at the left."""
    for j, row in enumerate(rows):
        v, a = y - (j + 0.5) * line, x
        for k, (w, wide) in enumerate(zip(row, widths, strict=True)):
            ink = "mutedtext" if j == 0 else (inks or {}).get((j, k), "ink")
            if w == "+":
                hook(c, a + wide / 2, v)
            elif w == "-":
                cross(c, a + wide / 2, v)
            elif w and k in lefts:
                words(c, a + 0.1, v, w, "right", ink)
            elif w:
                words(c, a + wide / 2, v, w, "center", ink)
            a += wide
        c.segment((x, y - (j + 1) * line), (x + sum(widths), y - (j + 1) * line), color="ink" if j == 0 else "#D5D9DE", width=0.9 if j == 0 else 0.6)


__all__ = ["EDGE", "FULL", "GREY", "IONS", "NEG", "OTHER", "OTHERNEG", "POS", "RIGHT", "STRUT", "WRONG", "arrow", "cross", "empty", "figure", "hook", "ion", "layer", "lines", "note", "page", "table", "tint", "words"]
