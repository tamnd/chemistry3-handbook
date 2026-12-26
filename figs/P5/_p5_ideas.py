"""Maps of ideas for P5: boxes with arrows between them.

    a = box(c, 2, 3, 3.0, 0.9, "one gap in the light")
    b = box(c, 8, 3, 3.0, 0.9, ["two levels", "one difference"])
    link(c, a, b, "what fits")

The canvas is in centimetres (_p5.page).
"""

import math

from _p5 import GREY, STRUT, tint


def box(c, x, y, w, h, lines, colour=GREY, strong=False, line=0.42):
    """An idea in a box with its middle at (x, y). lines is one string or a list of lines; one that starts with $ is math.
    Gives (x, y, w, h) for `link`."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=colour, width=1.4 if strong else 0.8,
                   fill=tint(colour, 0.8 if strong else 0.92))
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t)
    return x, y, w, h


def _edge(b, q):
    """The point where the line from the middle of the box b to the point q leaves the box."""
    x, y, w, h = b
    dx, dy = q[0] - x, q[1] - y
    t = min(w / 2 / abs(dx) if dx else 9e9, h / 2 / abs(dy) if dy else 9e9)
    return x + t * dx, y + t * dy


def link(c, a, b, words="", side=1, colour="ink", dash="solid", at=0.5, width=0.9, back=False, gap=0.05):
    """An arrow from the box a to the box b, and what it means beside it: to the left of the way for side=1. back gives it
    two heads."""
    p, q = _edge(a, b), _edge(b, a)
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    if d <= 2 * gap:
        raise ValueError("the two boxes touch, so there is no room for an arrow")
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    p, q = (p[0] + gap * u[0], p[1] + gap * u[1]), (q[0] - gap * u[0], q[1] - gap * u[1])
    c.arrow(p, q, color=colour, width=width, dash=dash, both=back)
    if words:
        m = (p[0] + at * (q[0] - p[0]), p[1] + at * (q[1] - p[1]))
        c.text(m, words, pos=math.degrees(math.atan2(side * u[0], -side * u[1])),
               color="mutedtext" if colour == "ink" else colour, gap=3)


__all__ = ["box", "link"]
