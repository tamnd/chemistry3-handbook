"""Shared by the figures of B2: the page in centimetres, the four colours of the books, the carriers and the table of the four books.

    page(c, 5.35, 2.4)
    atp(c, 2.0, 3.0); adp(c, 4.0, 3.0); phosphate(c, 5.0, 3.0)
    tray(c, 6.5, 3.0, full=True)                 # NADH; full=False is NAD+, square=True is FADH2 or QH2
    proton(c, 8.0, 3.0)
    books(c, 0.3, 4.2, 7.0, {"carbon": ("6", "2 x 3"), "electrons": ("24", "20 and 4")}, heads=("in", "out"))

A book has a colour and a sign, so that a figure reads in grey too: carbon is a full black disc, electrons are two blue dots,
protons an orange plus in a circle, Gibbs energy a green arrow that falls. The shapes of the carriers are in Section 1 of
docs/plan/volumes/B2.md, and no figure draws them in another way.
"""

import math

from chb.figlib import tint

CARBON, ELECTRON, PROTON, GIBBS, PHOSPHATE = "#1F2937", "#1D4ED8", "#C2410C", "#15803D", "#86198F"
BOOKS = {"carbon": CARBON, "electrons": ELECTRON, "protons": PROTON, "phosphate": PHOSPHATE, "Gibbs energy": GIBBS}
LABEL = "#BE123C"                        # a labelled carbon atom: full disc with a ring; a plain one is an open disc
RIGHT, WRONG = "#0F6868", "#BE123C"
GREY = "#6B7280"
STRUT = r"\strut "                       # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    """The mark of a wrong thing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    """The mark of a right thing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


def note(c, x, y, words="invented for this page", pos="left"):
    """What the numbers of a figure are: computed, measured or invented for this page. Its right end is at (x, y)."""
    c.text((x, y), STRUT + words, pos=pos, color="mutedtext", gap=0)


def _corners(x, y, r):
    return [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in (210, 90, 330)]


def _nucleotide(c, x, y, r, full, words):
    pts = _corners(x, y, r)
    c.polygon(pts, fill=tint(PHOSPHATE, 0.88), color=PHOSPHATE, width=1.2)
    for k, p in enumerate(pts):
        c.circle(p, 0.27 * r, fill=PHOSPHATE if k < full else "white", color=PHOSPHATE, width=1.0)
    if words:
        c.text((x, y - 0.5 * r), STRUT + words, pos="below", gap=6)


def atp(c, x, y, r=0.36, words="ATP"):
    """ATP: a triangle with three full corners, one for each phosphate."""
    _nucleotide(c, x, y, r, 3, words)


def adp(c, x, y, r=0.36, words="ADP"):
    """ADP: the same triangle with two full corners. The corner at the right is empty."""
    _nucleotide(c, x, y, r, 2, words)


def phosphate(c, x, y, r=0.1, words=r"$\mathrm{P_i}$"):
    """A phosphate in the water: the full corner without its triangle."""
    c.circle((x, y), r, fill=PHOSPHATE, color=PHOSPHATE, width=1.0)
    if words:
        c.text((x, y - r), STRUT + words, pos="below", gap=4)


def tray(c, x, y, full=True, square=False, r=0.3, words=None):
    """A carrier of electrons: a round tray for NAD and NADP, a square one for FAD and for ubiquinone. A full tray has two dots.
    words is the name under it, "" for none; without it a round tray is NADH or NAD+, and a square one FADH2 or FAD."""
    ink = tint(ELECTRON, 0.86)
    if square:
        c.rounded_rect(x - 0.92 * r, y - 0.92 * r, x + 0.92 * r, y + 0.92 * r, 0.06, fill=ink if full else "white", color=ELECTRON, width=1.3)
    else:
        c.circle((x, y), r, fill=ink if full else "white", color=ELECTRON, width=1.3)
    if full:
        for s in (-1, 1):
            c.circle((x + 0.38 * s * r, y), 0.2 * r, fill=ELECTRON, color=ELECTRON, width=0.6)
    if words is None:
        words = {(True, False): "NADH", (False, False): r"$\mathrm{NAD^+}$", (True, True): r"$\mathrm{FADH_2}$", (False, True): "FAD"}[bool(full), bool(square)]
    if words:
        c.text((x, y - r), STRUT + words, pos="below", gap=4)


def proton(c, x, y, r=0.13):
    """A proton in the water: a small plus in a circle."""
    c.circle((x, y), r, fill="white", color=PROTON, width=1.1)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=PROTON, width=1.2)
    c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color=PROTON, width=1.2)


def carbon(c, x, y, labelled=False, r=0.14):
    """A carbon atom in a count: open when it is plain, full with a ring around it when it has a label."""
    if labelled:
        c.circle((x, y), 1.45 * r, fill="white", color=LABEL, width=0.9)
        c.circle((x, y), r, fill=LABEL, color=LABEL, width=0.9)
    else:
        c.circle((x, y), r, fill="white", color=CARBON, width=1.3)


def sign(c, book, x, y, r=0.13):
    """The sign of one of the books, in its colour."""
    if book == "carbon":
        c.circle((x, y), 0.8 * r, fill=CARBON, color=CARBON, width=0.8)
    elif book == "electrons":
        for s in (-1, 1):
            c.circle((x + 0.6 * s * r, y), 0.4 * r, fill=ELECTRON, color=ELECTRON, width=0.6)
    elif book == "protons":
        proton(c, x, y, r)
    elif book == "phosphate":
        c.polygon([(x - r, y - 0.8 * r), (x, y + r), (x + r, y - 0.8 * r)], fill=PHOSPHATE, color=PHOSPHATE, width=0.8)
    elif book == "Gibbs energy":
        c.arrow((x, y + 1.3 * r), (x, y - 1.3 * r), color=GIBBS, width=1.6)
    else:
        raise ValueError(f"{book} is not one of {', '.join(BOOKS)}")


def books(c, x, y, width, rows, heads=("in", "out"), first=2.9, line=0.5):
    """The four books of a path as a table with its upper left corner at (x, y): one row for each book with its sign, and one
    column for each head. rows gives the words of a row by its book. The order is that of BOOKS on every page."""
    for book in rows:
        if book not in BOOKS:
            raise ValueError(f"{book} is not one of {', '.join(BOOKS)}")
    col = (width - first) / len(heads)
    for k, h in enumerate(heads):
        c.text((x + first + (k + 0.5) * col, y - 0.5 * line), STRUT + h, color="mutedtext")
    c.segment((x, y - line), (x + width, y - line), color="ink", width=0.9)
    j = 1
    for book, ink in BOOKS.items():
        if book not in rows:
            continue
        words = rows[book]
        if len(words) != len(heads):
            raise ValueError(f"{book} has {len(words)} words for {len(heads)} columns")
        v = y - (j + 0.5) * line
        sign(c, book, x + 0.2, v)
        c.text((x + 0.45, v), STRUT + book, pos="right", color=ink, gap=0)
        for k, w in enumerate(words):
            c.text((x + first + (k + 0.5) * col, v), STRUT + w)
        j += 1
        c.segment((x, y - j * line), (x + width, y - j * line), color="#D5D9DE", width=0.6)


__all__ = ["BOOKS", "CARBON", "ELECTRON", "GIBBS", "GREY", "LABEL", "PHOSPHATE", "PROTON", "RIGHT", "STRUT", "WRONG", "adp", "atp", "books", "carbon", "cross",
           "hook", "note", "page", "phosphate", "proton", "sign", "tint", "tray"]
