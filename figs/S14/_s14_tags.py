"""A symbol, a formula or a card cut into parts, each part with a line to its meaning, and maps of ideas from boxes and
arrows. The words say the meaning, and the colour only helps the eye."""

import math

from chb.figlib import tint

INKS = ("#0F6868", "#B45309", "#1D4ED8", "#BE123C", "#86198F")
STRUT = r"\strut "


def part(c, p, words, to, size="", colour="ink", math_label=False, gap=0.28, pos=None):
    """A meaning at the point `to`, with a thin line to the part of the symbol at p. The line stops `gap` before the part,
    and a small dot marks its end."""
    d = math.hypot(to[0] - p[0], to[1] - p[1])
    if d <= gap:
        raise ValueError("the meaning stands on the part")
    end = (p[0] + (to[0] - p[0]) * gap / d, p[1] + (to[1] - p[1]) * gap / d)
    c.segment(end, to, color=colour, width=0.6)
    c.circle(end, 0.035, color=colour, fill=colour, width=0.3)
    if pos is None:
        pos = "right" if to[0] - p[0] > 0.3 else "left" if p[0] - to[0] > 0.3 else "above" if to[1] > p[1] else "below"
    c.label(to, words, pos=pos, color=colour, math=math_label, size=size, gap=2.5)


def box(c, x, y, w, h, lines, colour="#6B7280", strong=False, math_label=False):
    """An idea in a box with its middle at (x, y). lines is one string or a list of lines. Gives (x, y, w, h)."""
    lines = [lines] if isinstance(lines, str) else lines
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=colour, width=1.4 if strong else 0.8, fill=tint(colour, 0.8 if strong else 0.92))
    for k, t in enumerate(lines):
        c.label((x, y + 0.42 * ((len(lines) - 1) / 2 - k)), t if math_label else STRUT + t, pos="center", math=math_label)
    return x, y, w, h


def _edge(b, q):
    """The point where the line from the middle of the box b to the point q leaves the box."""
    x, y, w, h = b
    dx, dy = q[0] - x, q[1] - y
    t = min(w / 2 / abs(dx) if dx else 9e9, h / 2 / abs(dy) if dy else 9e9)
    return x + t * dx, y + t * dy


def link(c, a, b, words="", side=1, colour="ink", dash="solid", at=0.5):
    """An arrow from the box a to the box b, and what the arrow means beside it: over or left of it for side=1."""
    p, q = _edge(a, b), _edge(b, a)
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    p, q = (p[0] + 0.05 * u[0], p[1] + 0.05 * u[1]), (q[0] - 0.05 * u[0], q[1] - 0.05 * u[1])
    c.arrow(p, q, color=colour, width=0.9, dash=dash)
    if words:
        m = (p[0] + at * (q[0] - p[0]), p[1] + at * (q[1] - p[1]))
        n = (-u[1] * side, u[0] * side)
        c.text(m, words, pos=math.degrees(math.atan2(n[1], n[0])), color="mutedtext", gap=3)


__all__ = ["INKS", "STRUT", "box", "link", "part"]
