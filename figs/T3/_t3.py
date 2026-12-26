"""Shared by the figures of T3: the page in centimetres, the colours, the four arrows of T1, and the heap.

    pr = process(c, 3.5, 3.6, "make it", goes_in=["reagents 4.70 kg"], product="1 kg", waste=3.70, one=0.25)

A process is a box with a dotted line. The product leaves to the right in blue-grey, and what leaves for good lies below the box
as a heap of ochre squares with hatching. One square is the same mass in the product and in the heap, and `ruler` says which
(docs/plan/volumes/T3.md, section 1). A figure with squares keeps the default aspect of `figure`, so that a
square stays a square; aspect="auto" is for graphs. Green is no colour for "better", and no figure has a leaf as a mark.
"""

import math

from chb.figlib import BACK, FILL, LABEL, MAIN, MARK, tint

MASS, ENERGY, ROUND, GONE = "#465B73", "#B91C1C", "#6D28D9", "#8F5B00"      # the four colours of T1
LINE = "#D9480F"                              # the dotted line round a part of the world, and nothing else
WATER = "#1F6FB8"
GREY = "#6B7280"
RIGHT, WRONG = "#0F6868", "#BE123C"
COLOUR = {"mass": MASS, "energy": ENERGY, "round": ROUND, "gone": GONE}
STRUT = r"\strut "                            # keeps the words of a row on one line
FIRST = ("measured", "computed", "invented", "counted", "simulated", "claimed", "modelled", "our")


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, lines, pos="center", colour="ink", line=0.4, **kw):
    """One line or a list of lines, with the middle of the block at (x, y). A line that starts with $ is math."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t, pos=pos, color=colour, **kw)


def says(c, x, y, what, pos="left"):
    """Where the numbers of a figure come from, with the right end of the words at (x, y)."""
    if what.split()[0] not in FIRST:
        raise ValueError(f"{what}: the first word is one of {', '.join(FIRST)}")
    c.text((x, y), STRUT + what, pos=pos, color="mutedtext", gap=0)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    """The mark of a wrong thing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    """The mark of a right thing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


# ---------------------------------------------------------------------------------------------- the four arrows
def arrow(c, points, kind="mass", colour=None, width=1.2, dash="solid"):
    """An arrow through the points: plain for mass, wavy for energy, a double head for what goes round again, and a bar at the end
    for what leaves for good."""
    ink = colour or COLOUR[kind]
    pts = [tuple(p) for p in points]
    p, q = pts[-2], pts[-1]
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    if d < 0.3:
        raise ValueError(f"an arrow of {d:.2f} cm is too short for its mark")
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    if kind == "energy":
        end = d - 0.2
        n = max(round(end / 0.34), 1)
        pts = pts[:-2]
        for i in range(12 * n + 1):
            s, t = end * i / (12 * n), 0.07 * math.sin(2 * math.pi * i / 12)
            pts.append((p[0] + s * u[0] - t * u[1], p[1] + s * u[1] + t * u[0]))
        pts.append(q)
    c.path(pts, color=ink, width=width, dash=dash, arrow="->")
    if kind == "round":
        back = (q[0] - 0.13 * u[0], q[1] - 0.13 * u[1])
        c.path([(back[0] - 0.05 * u[0], back[1] - 0.05 * u[1]), back], color=ink, width=width, arrow="->")
    if kind == "gone":
        c.segment((q[0] - 0.15 * u[1], q[1] + 0.15 * u[0]), (q[0] + 0.15 * u[1], q[1] - 0.15 * u[0]), color=ink, width=1.6)


def dotted_box(c, x0, y0, x1, y1, r=0.25):
    """The line of an account as a box with round corners."""
    c.rounded_rect(x0, y0, x1, y1, r, color=LINE, width=1.7, dash="dotted", layer=MARK)


# ---------------------------------------------------------------------------------------------- squares of mass
def square(c, x, y, a, colour, part=1.0, hatch=False):
    """One square of mass with its lower left corner at (x, y) and the side a. part draws only this share of its width."""
    w = a * part
    c.polygon([(x, y), (x + w, y), (x + w, y + a), (x, y + a)], fill=tint(colour, 0.72 if hatch else 0.55), color=colour, width=0.6, layer=FILL)
    if hatch:
        for s in (0.5, 1.0, 1.5):
            p = (x + s * a, y) if s <= 1 else (x + a, y + (s - 1) * a)
            q = (x, y + s * a) if s <= 1 else (x + (s - 1) * a, y + a)
            if p[0] <= x + w + 1e-9:
                c.segment(p, q, color=colour, width=0.5, layer=MAIN)


def rows_of(n, base=None):
    """How n squares lie in a heap: the number in each row from the bottom. Each row is one square shorter than the one under it.
    base is the length of the first row. Without it the heap is as steep as it can be."""
    n = math.ceil(n - 1e-9)
    if base is None:
        base = math.ceil((math.sqrt(8 * n + 1) - 1) / 2)
    out, left, k = [], n, base
    while left > 0:
        if k <= 0:
            raise ValueError(f"{n} squares do not fit on a first row of {base}")
        out.append(min(k, left))
        left, k = left - out[-1], k - 1
    return out


def heap(c, x, y, mass, one, a=0.3, base=None, colour=GONE, hatch=True):
    """A heap of `mass`, in squares of the mass `one` each and the side a, with the middle of its floor at (x, y). The last square
    is cut to the share that is left, so that the area is true. Gives (left, right, top) of the heap."""
    n = mass / one
    if n > 1200:
        raise ValueError(f"{n:.0f} squares are too many: take a larger mass for one square")
    rows = rows_of(n, base)
    done, whole = 0, math.ceil(n - 1e-9)
    for r, k in enumerate(rows):
        full = rows[0] - r                                           # where the row would begin if it were complete
        for i in range(k):
            done += 1
            square(c, x - full * a / 2 + i * a, y + r * a, a, colour, n - whole + 1 if done == whole else 1.0, hatch)
    c.segment((x - rows[0] * a / 2 - 0.15, y), (x + rows[0] * a / 2 + 0.15, y), color=GREY, width=0.8)
    return x - rows[0] * a / 2, x + rows[0] * a / 2, y + len(rows) * a


def block(c, x, y, mass, one, a=0.3, cols=2, colour=MASS):
    """The product: squares without hatching in rows of `cols`, with the lower left corner at (x, y). Gives (right, top)."""
    n = mass / one
    whole = math.ceil(n - 1e-9)
    for i in range(whole):
        square(c, x + (i % cols) * a, y + (i // cols) * a, a, colour, n - whole + 1 if i == whole - 1 else 1.0)
    return x + min(cols, whole) * a, y + math.ceil(whole / cols) * a


def ruler(c, x, y, text, a=0.3, colour=GREY):
    """The key of every heap: one square and the mass that it stands for."""
    c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill=None, color=colour, width=0.8)
    c.text((x + a, y + a / 2), STRUT + "one square is " + text, pos="right", color="mutedtext", gap=4)


def process(c, x, y, name, w=2.4, h=1.3, goes_in=(), product="", waste=None, product_mass=1.0, one=0.25, a=0.3, base=None, cols=2, energy="", back="",
            drop=0.75, reach=1.5, line=True):
    """The picture of the volume: a box with its middle at (x, y) and a dotted line round it, arrows with words that come in from the
    left, the product as squares on the right, and the heap below. `energy` is the word at a wavy arrow from above, `back` the word
    at what goes round again over the top. Not both. Gives a dict with the edges: box, heap and right."""
    if energy and back:
        raise ValueError("energy and back need the same place")
    x0, x1, y0, y1 = x - w / 2, x + w / 2, y - h / 2, y + h / 2
    c.rounded_rect(x0, y0, x1, y1, 0.12, color="ink", width=1.1, fill=tint(GREY, 0.92))
    words(c, x, y, name)
    if line:
        dotted_box(c, x0 - 0.22, y0 - 0.22, x1 + 0.22, y1 + 0.22)
    for i, t in enumerate(goes_in):
        yy = y + (h - 0.3) * ((len(goes_in) - 1) / 2 - i) / max(len(goes_in), 1)
        arrow(c, [(x0 - 0.22 - reach * 0.6, yy), (x0, yy)])
        words(c, x0 - 0.3 - reach * 0.6, yy, t, pos="left", colour=MASS)
    high = math.ceil(product_mass / one / cols) * a
    arrow(c, [(x1, y), (x1 + 0.22 + reach * 0.6, y)])
    right, top = block(c, x1 + 0.35 + reach * 0.6, y - high / 2, product_mass, one, a, cols)
    if product:
        words(c, (x1 + 0.35 + reach * 0.6 + right) / 2, top + 0.28, product, colour=MASS)
    out = {"box": (x0, y0, x1, y1), "right": right, "heap": None}
    if waste:
        tall = len(rows_of(waste / one, base)) * a
        floor = y0 - drop - tall
        arrow(c, [(x, y0), (x, y0 - drop + 0.08)], "gone")
        out["heap"] = (*heap(c, x, floor, waste, one, a, base), floor)
    if energy:
        arrow(c, [(x, y1 + 1.15), (x, y1)], "energy")
        words(c, x + 0.15, y1 + 0.85, energy, pos="right", colour=ENERGY)
    if back:
        t = y1 + 0.75
        arrow(c, [(x1 - 0.3, y1), (x1 - 0.3, t), (x0 + 0.3, t), (x0 + 0.3, y1)], "round")
        words(c, x, t + 0.25, back, colour=ROUND)
    return out


# ---------------------------------------------------------------------------------------------- walls of dots and boxes with arrows
def wall(c, x, y, kinds, cols=25, step=0.2, r=0.06):
    """A wall of small marks, one for each thing, row by row from the top left at (x, y). kinds is a list of (number, mark, colour); the
    mark is "dot", "ring", "square" or "cross", so that the wall reads without colour. Gives the lowest y."""
    i = 0
    for n, mark, ink in kinds:
        for _ in range(n):
            p = (x + (i % cols) * step, y - (i // cols) * step)
            if mark in ("dot", "ring"):
                c.circle(p, r, fill=ink if mark == "dot" else None, color=ink, width=0.7)
            elif mark == "square":
                c.polygon([(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)], fill=tint(ink, 0.6), color=ink, width=0.7)
            else:
                cross(c, *p, r=r, colour=ink, width=0.9)
            i += 1
    return y - ((i - 1) // cols) * step


def box(c, x, y, w, h, lines, colour=GREY, strong=False, line=0.4):
    """An idea in a box with its middle at (x, y). lines is one string or a list of lines; one that starts with $ is math.
    Gives (x, y, w, h) for `link`."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=colour, width=1.4 if strong else 0.8, fill=tint(colour, 0.8 if strong else 0.92))
    words(c, x, y, lines, line=line)
    return x, y, w, h


def _edge(b, q):
    """The point where the line from the middle of the box b to the point q leaves the box."""
    x, y, w, h = b
    dx, dy = q[0] - x, q[1] - y
    t = min(w / 2 / abs(dx) if dx else 9e9, h / 2 / abs(dy) if dy else 9e9)
    return x + t * dx, y + t * dy


def link(c, a, b, says_="", side=1, colour="ink", dash="solid", at=0.5, width=0.9, gap=0.05):
    """An arrow from the box a to the box b, and what it means beside it: to the left of the way for side=1."""
    p, q = _edge(a, b), _edge(b, a)
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    if d <= 2 * gap:
        raise ValueError("the two boxes touch, so there is no room for an arrow")
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    p, q = (p[0] + gap * u[0], p[1] + gap * u[1]), (q[0] - gap * u[0], q[1] - gap * u[1])
    c.arrow(p, q, color=colour, width=width, dash=dash)
    if says_:
        m = (p[0] + at * (q[0] - p[0]), p[1] + at * (q[1] - p[1]))
        c.text(m, says_, pos=math.degrees(math.atan2(side * u[0], -side * u[1])), color="mutedtext" if colour == "ink" else colour, gap=3)


__all__ = ["BACK", "COLOUR", "ENERGY", "FILL", "GONE", "GREY", "LABEL", "LINE", "MAIN", "MARK", "MASS", "RIGHT", "ROUND", "STRUT", "WATER", "WRONG", "arrow", "block",
           "box", "cross", "dotted_box", "heap", "hook", "link", "page", "process", "rows_of", "ruler", "says", "square", "tint", "wall", "words"]
