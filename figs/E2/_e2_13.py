"""Shared by the figures of E2, Chapter 13: sheets of paper, glasses, boxes, a hand, and marks for a number and for "below"."""

from _e2_02 import BLUE, bottle, spread
from _e2_03 import car, meadow
from _e2_04 import (
    AIR,
    BACK,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SOIL,
    STUFF,
    WATER,
    Ladder,
    Plot,
    card,
    cloud,
    figure,
    flow,
    ground,
    house,
    lines,
    math,
    mix,
    np,
    page,
    person,
    photon,
    rows,
    sun,
    tint,
    way,
    words,
)

COLOURS = "real"
MEASURED, INVENTED = "#1F2328", "#6B7280"
WET, PAPER, SKIN, DIRT = "#BAE6FD", "#FFFEFA", "#F2D3BC", "#7C5A3A"
LINE = "#B45309"                           # a limit, in words and as a line
LAMP = "#DC2626"


def rect(c, x0, y0, x1, y1, fill=None, color=INK, width=0.9, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, **kw)


def sheet(c, x0, y0, x1, y1, fold=0.32):
    """A sheet of paper with its upper right corner turned down."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1 - fold), (x1 - fold, y1), (x0, y1)], fill=PAPER, color=GREY, width=1.0, layer=FILL)
    c.polygon([(x1 - fold, y1), (x1, y1 - fold), (x1 - fold, y1 - fold)], fill="#E7E5E4", color=GREY, width=0.8, layer=FILL)


def rule(c, x0, x1, y, color=GREY, width=0.5, dash="solid"):
    c.segment((x0, y), (x1, y), color=color, width=width, dash=dash)


def glass(c, x, y, w=0.7, h=1.0, level=0.75, fill=WET, line=WATER):
    """A glass that stands on (x, y), a little wider above."""
    side = lambda t: (0.42 + 0.08 * t) * w
    if level > 0:
        c.polygon([(x - side(0), y), (x + side(0), y), (x + side(level), y + level * h), (x - side(level), y + level * h)], fill=fill, color=None, layer=FILL)
        c.segment((x - side(level), y + level * h), (x + side(level), y + level * h), color=line, width=0.9)
    c.path([(x - side(1), y + h), (x - side(0), y), (x + side(0), y), (x + side(1), y + h)], color=INK, width=1.3)


def cooler(c, x, y, w=1.7, h=0.95, color="#93C5FD"):
    """A box with a lid that keeps bottles cold. It stands on (x, y)."""
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.08, fill=color, color=INK, width=1.1, layer=FILL)
    c.rounded_rect(x - w / 2 - 0.08, y + h, x + w / 2 + 0.08, y + h + 0.22, 0.06, fill="white", color=INK, width=1.1, layer=FILL)
    c.path([(x - 0.3, y + h + 0.22), (x - 0.3, y + h + 0.42), (x + 0.3, y + h + 0.42), (x + 0.3, y + h + 0.22)], color=INK, width=1.3)


def machine(c, x, y, w=1.7, h=1.2):
    """An instrument with a screen that shows a peak. It stands on (x, y)."""
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.1, fill="#E5E7EB", color=INK, width=1.2, layer=FILL)
    rect(c, x - 0.36 * w, y + 0.36 * h, x + 0.36 * w, y + 0.86 * h, "#0F172A", INK, 0.8, layer=FILL)
    t = np.linspace(-1, 1, 60)
    c.path([(x + 0.32 * w * v, y + h * (0.44 + 0.33 * math.exp(-((v - 0.15) / 0.16) ** 2))) for v in t], color="#86EFAC", width=1.2)
    for k in range(3):
        c.point((x + (-0.24 + 0.24 * k) * w, y + 0.17 * h), color=GREY, r=1.6)


def hand(c, x, y, s=1.0, color=SKIN):
    """A hand in a glove that comes from the right and holds something at (x, y)."""
    at = lambda u, v: (x + s * u, y + s * v)
    c.polygon([at(1.35, -0.22), at(0.55, -0.26), at(0.15, -0.2), at(0.0, -0.1), at(0.0, 0.0), at(0.4, 0.02), at(0.05, 0.12), at(0.05, 0.24), at(0.5, 0.26), at(0.75, 0.24),
               at(1.35, 0.2)], fill=color, color=INK, width=0.9, layer=FILL)
    c.segment(at(1.02, -0.24), at(1.02, 0.22), color=INK, width=0.9)


def grain(c, x, y, r=0.05, color=STUFF, seed=1):
    """A grain with corners."""
    turn = np.random.default_rng(seed)
    a = np.sort(turn.uniform(0, 2 * math.pi, 7))
    c.polygon([(x + r * math.cos(v), y + r * math.sin(v)) for v in a], fill=color, color=color, width=0.4)


def below(c, x0, x1, y, color=INK, high=0.17, k=0.72):
    """The mark of a result below the limit: a band from zero at x0 up to the limit at x1."""
    c.rounded_rect(x0, y - high / 2, x1, y + high / 2, 0.05, fill=tint(color, k), color=color, width=0.8, layer=FILL)


def ring(c, x0, y0, x1, y1, color=LAMP, width=1.8):
    """A ring drawn by hand around the frame."""
    t = np.linspace(0.1, 2 * math.pi + 0.35, 90)
    mx, my, a, b = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2
    c.path([(mx + a * (1 + 0.02 * u) * math.cos(u), my + b * (1 + 0.035 * u) * math.sin(u)) for u in t], color=color, width=width)


def table(c, x0, y, widths, cells, step=0.55, head=True, color=INK, size=None, bold=0):
    """Rows of words under each other. widths are the widths of the columns; the first line is the head."""
    at = [x0]
    for w in widths:
        at.append(at[-1] + w)
    for r, line in enumerate(cells):
        for k, text in enumerate(line):
            kw = {"size": size} if size else {}
            words(c, at[k], y - r * step, rf"\textbf{{{text}}}" if head and r == 0 and text else text, GREY if head and r == 0 else color, pos="right", **kw)
    if head:
        rule(c, x0, at[-1], y - step / 2)
    return y - (len(cells) - 1) * step


__all__ = ["AIR", "BACK", "BLUE", "COMPUTED", "DIRT", "FILL", "FINE", "FULL", "GREY", "INK", "INVENTED", "LAMP", "LIFE", "LINE", "MEASURED", "PAPER", "SKIN", "SOIL", "STUFF", "WATER", "WET",
           "Ladder", "Plot", "below", "bottle", "car", "card", "cloud", "cooler", "figure", "flow", "glass", "grain", "ground", "hand", "house", "lines", "machine", "math", "meadow", "mix",
           "np", "page", "person", "photon", "rect", "ring", "rows", "rule", "sheet", "spread", "sun", "table", "tint", "way", "words"]
