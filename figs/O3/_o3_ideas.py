"""Maps of ideas for O3: boxes with arrows, a tree of questions, cards, sheets with empty lines, and years on a line.

    a = box(c, 2, 3, 3.0, 0.9, "one rate law")
    b = box(c, 8, 3, 3.0, 0.9, ["three", "mechanisms"])
    link(c, a, b, "leaves")
    tree(c, ("Does it break here?", [("yes", "model A"), ("no", ("Mixed pairs?", [("yes", "B"), ("no", "C")]))]), 6.5, 6, 13)

The canvas is in centimetres (_o3.page).
"""

import math

from _o3 import GREY, STRUT, tint

INKS = ("#4C5FA8", "#8A6A2B", "#6B4E8A", "#0F6868", "#1D4ED8", "#B45309")


def _say(t):
    return t if t.startswith("$") else STRUT + t


def box(c, x, y, w, h, lines, colour=GREY, strong=False, line=0.42):
    """An idea in a box with its middle at (x, y). lines is one string or a list of lines; one that starts with $ is math.
    Gives (x, y, w, h) for `link`."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=colour, width=1.4 if strong else 0.8,
                   fill=tint(colour, 0.8 if strong else 0.92))
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), _say(t))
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


def tree(c, node, x, y, wide, down=1.7, size=(2.6, 0.8), colour=GREY):
    """A tree of questions. node is (words, [(answer, node), ...]) or words for a leaf; words is a string or a list of lines.
    wide is the room of the whole tree in centimetres, shared by the leaves. Gives the box of the root."""
    words, ways = node if isinstance(node, tuple) else (node, [])

    def leaves(n):
        return sum(leaves(m) for _, m in n[1]) if isinstance(n, tuple) else 1

    top = box(c, x, y, *size, words, colour=colour if ways else INKS[0], strong=not ways)
    left = x - wide / 2
    for answer, way in ways:
        room = wide * leaves(way) / leaves(node)
        below = tree(c, way, left + room / 2, y - down, room, down, size, colour)
        link(c, top, below, answer, side=1 if left + room / 2 < x else -1)
        left += room
    return top


def card(c, x, y, w, h, title, lines=(), colour=GREY, line=0.44, number=""):
    """A card with its left upper corner at (x, y): a coloured head with the title, and lines under it from the left."""
    head = 0.56
    c.rounded_rect(x, y - h, x + w, y, 0.12, color=colour, width=1.0, fill="white")
    c.rounded_rect(x, y - head, x + w, y, 0.12, color=colour, width=1.0, fill=tint(colour, 0.84))
    c.text((x + 0.18, y - head / 2), _say(title), pos="right", gap=0, color=colour)
    if number:
        c.text((x + w - 0.18, y - head / 2), _say(number), pos="left", gap=0, color=colour)
    for k, t in enumerate([lines] if isinstance(lines, str) else lines):
        c.text((x + 0.18, y - head - 0.32 - k * line), _say(t), pos="right", gap=0)


def blank(c, x, y, w, n=1, step=0.62):
    """n empty lines to write on, the first at the height y, with the left end at x."""
    for k in range(n):
        c.segment((x, y - k * step), (x + w, y - k * step), color="muted", width=0.6)


def sheet(c, x, y, w, h, title, rows, step=0.72, words=2.6):
    """A sheet of a paper lab with its left upper corner at (x, y): a title, and one row for each word of rows with an empty line."""
    c.rounded_rect(x, y - h, x + w, y, 0.06, color=GREY, width=0.8, fill="white")
    c.text((x + 0.25, y - 0.4), _say(title), pos="right", gap=0)
    for k, t in enumerate(rows):
        yy = y - 1.05 - k * step
        c.text((x + 0.25, yy), _say(t), pos="right", gap=0, color="mutedtext")
        blank(c, x + 0.25 + words, yy - 0.14, w - words - 0.5)


def years(c, x0, x1, y, first, last, events, colour=GREY, line=0.42):
    """A line of years from x0 to x1 at the height y. events is a list of (year, lines, side), with side 1 over the line and
    -1 under it, and a third number as 1.6 for a longer stem. Gives a function from a year to its x."""
    at = lambda year: x0 + (x1 - x0) * (year - first) / (last - first)
    c.arrow((x0, y), (x1 + 0.3, y), color=colour, width=1.2)
    for year, lines, side in events:
        s, stem = (1 if side > 0 else -1), 0.45 * abs(side)
        lines = [lines] if isinstance(lines, str) else list(lines)
        c.segment((at(year), y), (at(year), y + s * stem), color=colour, width=0.8)
        c.circle((at(year), y), 0.08, fill=colour, color=colour, width=0.6)
        rows = [r"\textbf{" + str(year) + "}"] + lines
        for k, t in enumerate(rows):
            c.text((at(year), y + s * (stem + 0.24) + (line * (len(rows) - 1 - k) if s > 0 else -line * k)), _say(t))
    return at


__all__ = ["GREY", "INKS", "blank", "box", "card", "link", "point", "sheet", "tree", "years"]
