"""Shared by the figures of I3: the page in centimetres, the colours of the volume, the dots of a count, levels with electrons, and sheets.

    page(c, FULL, 2.4)
    own(c, 1.0, 3.0, 7)                     # seven electrons of the metal: open dots
    gift(c, 4.0, 3.0, 10)                   # ten electrons that neighbours bring: filled dots, in pairs
    flight(c, 6.0, 2.0, 3, BETWEEN, ["ud", "ud", "ud"])      # three levels at one height with their electrons

A word stands beside each colour, so that a figure reads in grey too. The numbers are in _i3_numbers.py, the molecules in space in
_i3_complex.py, the clouds in _i3_cloud.py.
"""

import math
import re

from chb.figlib import boxes, tint

METAL, DISC = "#475569", "#CBD5E1"                                    # the metal: its line and its disc
CARBON, OXYGEN, HYDROGEN = "#64748B", "#C2410C", "#B45309"
PHOSPHINE, CHLORINE, NITROGEN = "#7C3AED", "#15803D", "#1D4ED8"
GIFT, OTHER = "#1D4ED8", "#BE123C"                                    # electrons of a neighbour; an electron from another metal
EMPTY = "#0E7490"                                                     # an empty place
FLOOR, BETWEEN, STAR = "#1D4ED8", "#0F6868", "#7C3AED"                # levels: of the neighbours' pairs, between them, with a star
RIGHT, WRONG = "#15803D", "#BE123C"                                   # only for the hook and the cross
EDGE, SHORE, SOFT = "#334155", "#94A3B8", "#F1F5F9"
STRUT = r"\strut "                                                    # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def say(c, x, y, words, pos="center", **kw):
    kw.setdefault("gap", 0)
    c.text((x, y), STRUT + words, pos=pos, **kw)


def ce(formula):
    """A formula in the short writing of the text, as [Fe(CO)4]^2- or Cp2Fe, for the canvas."""
    body, _, charge = formula.partition("^")
    body = re.sub(r"(?<=[A-Za-z)\]])(\d+)", r"_{\1}", body).replace("=", r"{=}").replace("-", r"{-}")
    return rf"$\mathrm{{{body}" + (rf"^{{{charge}}}" if charge else "") + "}$"


def bold(words):
    return rf"\textbf{{{words}}}"


def panel(c, x0, y0, x1, y1, title="", fill="white", hue=SHORE):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=hue, width=0.9, fill=fill)
    if title:
        say(c, (x0 + x1) / 2, y1 - 0.32, bold(title))


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


# --- the dots of a count

R, STEP, PAIR = 0.075, 0.19, 0.12


def _row(n, step, pair):
    """The places of n dots in a row, with a little more room after each pair."""
    return [k * step + (k // 2) * pair for k in range(n)]


def wide(n, step=STEP, pair=PAIR):
    return _row(n, step, pair)[-1] if n else 0.0


def own(c, x, y, n, r=R, step=STEP, pair=PAIR, hue=METAL):
    """n electrons of the metal as open dots, from x to the right. Gives the place of the last one."""
    for d in _row(n, step, pair):
        c.circle((x + d, y), r, fill="white", color=hue, width=1.2)
    return x + wide(n, step, pair)


def gift(c, x, y, n, r=R, step=STEP, pair=PAIR, hue=GIFT):
    """n electrons that come with neighbours as filled dots, from x to the right. Gives the place of the last one."""
    for d in _row(n, step, pair):
        c.circle((x + d, y), r, fill=hue, color=hue, width=1.2)
    return x + wide(n, step, pair)


def guest(c, x, y, r=R, hue=OTHER):
    """The electron that comes from another metal: a dot with a ring."""
    c.circle((x, y), r + 0.055, fill="white", color=hue, width=0.8)
    c.circle((x, y), r - 0.015, fill=hue, color=hue, width=0.8)


def legend(c, x, y, guests=False, step=4.2):
    """What the dots mean, on one line."""
    own(c, x, y, 1)
    say(c, x + 0.2, y, "electron of the metal", pos="right")
    gift(c, x + step, y, 1)
    say(c, x + step + 0.2, y, "electron of a neighbour", pos="right")
    if guests:
        guest(c, x + 2.12 * step, y)
        say(c, x + 2.12 * step + 0.22, y, "electron of the other metal", pos="right")


# --- levels

def flight(c, x, y, count, hue, held=(), w=0.5, gap=0.12, side=0.42, width=2.2):
    """count levels at one height with their middle at x. held has a word for each, "ud", "u" or "". Gives the two ends."""
    whole = count * w + (count - 1) * gap
    a = x - whole / 2
    for k in range(count):
        p = a + k * (w + gap)
        c.segment((p, y), (p + w, y), color=hue, width=width)
        if k < len(held) and held[k]:
            boxes.spin(c, p + w / 2, y + 0.42 * side, held[k], height=side)
    return a, a + whole


def span(c, x, a, b, words="", side="right", hue="ink", math=False):
    """An arrow with two ends between two heights, with its words."""
    m = (a + b) / 2
    c.arrow((x, m), (x, b), color=hue, width=0.9)
    c.arrow((x, m), (x, a), color=hue, width=0.9)
    if words:
        c.label((x + (0.12 if side == "right" else -0.12), m), words if math else STRUT + words, pos=side, gap=0, color=hue, math=math)


def curl(c, p, q, bulge, hue="ink", width=1.3, head=True, dash="solid", n=24):
    """A bent arrow from p to q; bulge is how far its middle stands to the left of the line."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    top = ((p[0] + q[0]) / 2 - 2 * bulge * u[1], (p[1] + q[1]) / 2 + 2 * bulge * u[0])
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * top[0] + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * top[1] + t * t * q[1])
           for t in (k / n for k in range(n + 1))]
    c.path(pts[:-2] if head else pts, color=hue, width=width, dash=dash)
    if head:
        c.arrow(pts[-4], pts[-1], color=hue, width=width)


# --- sheets

LINES = ("metal", "neighbours", "bonds to metals", "charge")


def sheet(c, x, y, title, rows, w=4.0, h=0.52, total="", note="", mark=None):
    """A sheet of a count with its upper left corner at (x, y): a title, rows of (words, number), a line and the total. mark is the row with
    a tinted field. Gives the height of the lower edge."""
    n = len(rows) + 1 + bool(title) + bool(note)
    low = y - n * h - 0.16
    c.rounded_rect(x, low, x + w, y, 0.1, color=METAL, width=1.1, fill="white")
    at = y - 0.08 - h / 2
    if title:
        say(c, x + w / 2, at, title)
        at -= h
    for k, (words, number) in enumerate(rows):
        if mark == k:
            c.rounded_rect(x + 0.08, at - h / 2 + 0.02, x + w - 0.08, at + h / 2 - 0.02, 0.05, color=None, fill=tint(GIFT, 0.86))
        say(c, x + 0.18, at, words, pos="right")
        say(c, x + w - 0.2, at, number, pos="left")
        at -= h
    c.segment((x + 0.15, at + h / 2), (x + w - 0.15, at + h / 2), color="ink", width=0.9)
    say(c, x + 0.18, at, bold("total"), pos="right")
    say(c, x + w - 0.2, at, bold(total) if total else r"\underline{\hspace{0.8cm}}", pos="left")
    if note:
        say(c, x + 0.18, at - h, note, pos="right")
    return low
