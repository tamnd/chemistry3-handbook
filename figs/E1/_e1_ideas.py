"""Maps of ideas, flow charts and trees of decisions, from boxes and arrows. The words say the meaning, and the colour only
helps the eye. An idea is a box with round corners, a question is a box with cut corners."""

import math

from chb.figlib import FILL, tint

STRUT = r"\strut "
LINE = 0.42


def _write(c, x, y, lines, math_label):
    for k, t in enumerate(lines):
        c.label((x, y + LINE * ((len(lines) - 1) / 2 - k)), t if math_label else STRUT + t, pos="center", math=math_label)


def box(c, x, y, w, h, lines, colour="#6B7280", strong=False, math_label=False):
    """An idea, or a step of a flow chart, with its middle at (x, y). lines is one string or a list of lines. Gives
    (x, y, w, h), which `link` takes."""
    lines = [lines] if isinstance(lines, str) else lines
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=colour, width=1.4 if strong else 0.8,
                   fill=tint(colour, 0.8 if strong else 0.92), layer=FILL)
    _write(c, x, y, lines, math_label)
    return x, y, w, h


def question(c, x, y, w, h, lines, colour="#1D4ED8"):
    """A question of a tree of decisions, with cut corners."""
    lines = [lines] if isinstance(lines, str) else lines
    k = min(0.28, h / 2)
    a, b, d, e = x - w / 2, x + w / 2, y - h / 2, y + h / 2
    c.path([(a + k, d), (b - k, d), (b, d + k), (b, e - k), (b - k, e), (a + k, e), (a, e - k), (a, d + k)], closed=True, color=colour, width=1.0,
           fill=tint(colour, 0.92), layer=FILL)
    _write(c, x, y, lines, False)
    return x, y, w, h


def _edge(b, q):
    """The point where the line from the middle of the box b to the point q leaves the box."""
    x, y, w, h = b
    dx, dy = q[0] - x, q[1] - y
    t = min(w / 2 / abs(dx) if dx else 9e9, h / 2 / abs(dy) if dy else 9e9)
    return x + t * dx, y + t * dy


def link(c, a, b, words="", side=1, colour="ink", dash="solid", at=0.5):
    """An arrow from the box a to the box b, and what the arrow means beside it: over it or left of it for side=1."""
    p, q = _edge(a, b), _edge(b, a)
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    p, q = (p[0] + 0.05 * u[0], p[1] + 0.05 * u[1]), (q[0] - 0.05 * u[0], q[1] - 0.05 * u[1])
    c.arrow(p, q, color=colour, width=0.9, dash=dash)
    if words:
        m = (p[0] + at * (q[0] - p[0]), p[1] + at * (q[1] - p[1]))
        n = (-u[1] * side, u[0] * side)
        c.text(m, words, pos=math.degrees(math.atan2(n[1], n[0])), color="mutedtext", gap=3)


def flow(c, x, y, steps, w=2.6, h=0.9, gap=0.6, down=False, colour="#6B7280"):
    """Steps in a row, or in a column with down=True, each with an arrow to the next one. (x, y) is the middle of the first
    box. Gives the boxes."""
    out = []
    for k, t in enumerate(steps):
        at = (x, y - k * (h + gap)) if down else (x + k * (w + gap), y)
        out.append(box(c, *at, w, h, t, colour))
    for a, b in zip(out, out[1:]):
        link(c, a, b)
    return out


__all__ = ["LINE", "STRUT", "box", "flow", "link", "question"]
