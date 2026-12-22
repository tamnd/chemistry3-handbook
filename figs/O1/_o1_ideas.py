"""Maps of ideas for O1: boxes with arrows, a path with gates, and a reaction map with points.

    a = box(c, 2, 3, 3.0, 0.9, "rich place")
    b = box(c, 8, 3, 3.0, 0.9, ["poor place", "with room"])
    link(c, a, b, "a pair goes")

The canvas is in centimetres (_o1.page).
"""

import math

from _o1 import STRUT, tint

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


def gates(c, x0, x1, y, questions, colours=INKS, h=1.5, words=None, open_=None):
    """A path from x0 to x1 at the height y with a gate for each question. A gate has its number over it and its question
    (a string or a list of lines) under it. open_ is a list of True, False or None: a gate that is open, shut, or not asked
    yet. Gives the x of each gate."""
    n = len(questions)
    step = (x1 - x0) / n
    c.path([(x0, y - 0.18), (x1, y - 0.18)], color="muted", width=0.8)
    c.path([(x0, y + 0.18), (x1, y + 0.18)], color="muted", width=0.8)
    c.arrow((x1 - 0.05, y), (x1 + 0.4, y), color="muted", width=1.2)
    at = []
    for k, q in enumerate(questions):
        x, colour = x0 + (k + 0.5) * step, colours[k % len(colours)]
        at.append(x)
        for s in (-1, 1):
            c.segment((x + 0.42 * s, y - h / 2 + 0.2), (x + 0.42 * s, y + h / 2 - 0.2), color=colour, width=2.2)
        c.arc((x, y + h / 2 - 0.2), 0.42, 0, 180, color=colour, width=2.2)
        state = None if open_ is None else open_[k]
        if state is False:
            for s in (-0.21, 0.0, 0.21):
                c.segment((x + s, y - h / 2 + 0.2), (x + s, y + h / 2 + 0.1), color=colour, width=1.2)
        c.text((x, y + h / 2 + 0.52), STRUT + str(k + 1), color=colour)
        for i, t in enumerate([q] if isinstance(q, str) else q):
            c.text((x, y - h / 2 - 0.2 - 0.42 * i), STRUT + t)
        if words:
            c.text((x, y - h / 2 - 0.2 - 0.42 * (1 if isinstance(q, str) else len(q)) - 0.05), STRUT + words[k], color=colour)
    return at


def reaction_map(c, places, ways, lit=(), size=(2.1, 0.72)):
    """A map of reactions. places is {key: (x, y, words)}; ways is a list of (from, to, number, colour). The number stands in
    a small ring on the arrow, and a list under the figure or the caption says what it means. With lit, the numbers in lit
    are strong and the others are grey. Two ways between the same places stand apart. Gives the boxes."""
    boxes = {k: box(c, x, y, *size, words) for k, (x, y, words) in places.items()}
    pairs = {}
    for a, b, *_ in ways:
        pairs[frozenset((a, b))] = pairs.get(frozenset((a, b)), 0) + 1
    seen = {}
    for a, b, number, colour in ways:
        key = frozenset((a, b))
        k, many = seen.get(key, 0), pairs[key]
        seen[key] = k + 1
        # the shift is measured to the left of one fixed direction, so that a way back stands on the other side
        s = 0.34 * (k - (many - 1) / 2) * (1 if a <= b else -1)
        on = not lit or number in lit
        ink = colour if on else "#B6BCC6"
        link(c, boxes[a], boxes[b], colour=ink, shift=s, width=1.5 if lit and on else 0.9)
        p, q = _edge(boxes[a], boxes[b]), _edge(boxes[b], boxes[a])
        d = math.hypot(q[0] - p[0], q[1] - p[1])
        n = (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
        f = 0.5 if many == 1 else 0.38           # two ways have their numbers nearer to their starts
        m = (p[0] + f * (q[0] - p[0]) + s * n[0], p[1] + f * (q[1] - p[1]) + s * n[1])
        c.circle(m, 0.17, fill="white", color=ink, width=0.8)
        c.text(m, str(number), color=ink)
    return boxes


__all__ = ["GREY", "INKS", "box", "gates", "link", "point", "reaction_map"]
