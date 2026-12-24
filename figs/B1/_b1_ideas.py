"""Maps of ideas and paths for B1: boxes with arrows.

    a = box(c, 2, 3, 3.0, 0.9, "sucrose")
    b = box(c, 8, 3, 3.0, 0.9, ["glucose and", "fructose"])
    link(c, a, b, "water")

The canvas is in centimetres (_b1.page).
"""

import math

from _b1 import STRUT, tint

INKS = ("#0F6868", "#B45309", "#1D4ED8", "#BE123C", "#86198F", "#4D7C0F")
GREY = "#6B7280"


def box(c, x, y, w, h, lines, colour=GREY, strong=False, line=0.42):
    """An idea in a box with its middle at (x, y). lines is one string or a list of lines; one that starts with $ is math.
    Gives (x, y, w, h) for `link`."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=colour, width=1.4 if strong else 0.8,
                   fill=tint(colour, 0.8 if strong else 0.92))
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t)
    return x, y, w, h


def point(x, y, w=0.5, h=0.5):
    """A place without a drawing of its own, for example a molecule that is drawn there, as an end of `link`."""
    return x, y, w, h


def _edge(b, q):
    """The point where the line from the middle of the box b to the point q leaves the box."""
    x, y, w, h = b
    dx, dy = q[0] - x, q[1] - y
    t = min(w / 2 / abs(dx) if dx else 9e9, h / 2 / abs(dy) if dy else 9e9)
    return x + t * dx, y + t * dy


def link(c, a, b, words="", side=1, colour="ink", dash="solid", at=0.5, shift=0.0, width=0.9, back=False, gap=0.05):
    """An arrow from the box a to the box b, and what it means beside it: to the left of the way for side=1. shift moves the
    arrow to the left of its way, so that two arrows between the same boxes stand apart. back gives it two heads."""
    p, q = _edge(a, b), _edge(b, a)
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    if d <= 2 * gap:
        raise ValueError("the two boxes touch, so there is no room for an arrow")
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    n = (-u[1], u[0])
    p = (p[0] + gap * u[0] + shift * n[0], p[1] + gap * u[1] + shift * n[1])
    q = (q[0] - gap * u[0] + shift * n[0], q[1] - gap * u[1] + shift * n[1])
    c.arrow(p, q, color=colour, width=width, dash=dash, both=back)
    if words:
        m = (p[0] + at * (q[0] - p[0]), p[1] + at * (q[1] - p[1]))
        c.text(m, words, pos=math.degrees(math.atan2(side * n[1], side * n[0])), color="mutedtext" if colour == "ink" else colour, gap=3)


__all__ = ["GREY", "INKS", "box", "link", "point"]
