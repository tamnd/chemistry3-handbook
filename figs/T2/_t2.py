"""Shared by the figures of T2: the page in centimetres, the colours of the volume, the three arrows of the three fluxes, the thin
slice with its profile, a pile of stages, and boxes with arrows for maps of ideas.

What crosses the slice has one colour on every page, and the arrow repeats it, so that a figure reads in grey too
(docs/plan/volumes/T2.md, section 1): momentum is blue-grey with a plain arrow, heat is red with a wavy arrow, molecules are green
with an arrow of dots. What stands still or holds back is ochre with hatching.

    page(c, 5.3, 2.6)
    flux(c, (1, 2), (3, 2), "molecules")
    s = slice_(c, 2, 1, 3.0, 2.2, "heat", profile=[(0, 1), (1, 0.3)])
"""

import math

from chb.figlib import BACK, FILL, LABEL, MAIN, MARK, tint

MOMENTUM, HEAT, MOLECULES = "#465B73", "#B91C1C", "#15803D"
STILL = "#8F5B00"                             # a wall, a film, a cake: what stands still or holds back
COLOUR = {"momentum": MOMENTUM, "heat": HEAT, "molecules": MOLECULES}
WATER, SUGAR = "#1F6FB8", "#9D174D"           # a liquid, and the sugar in it
GREY = "#6B7280"
RIGHT, WRONG = "#0F6868", "#BE123C"
STRUT = r"\strut "                            # keeps the words of a row on one line


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def words(c, x, y, lines, pos="center", colour="ink", line=0.4, **kw):
    """One line or a list of lines, with the middle of the block at (x, y). A line that starts with $ is math."""
    lines = [lines] if isinstance(lines, str) else list(lines)
    for k, t in enumerate(lines):
        c.text((x, y + line * ((len(lines) - 1) / 2 - k)), t if t.startswith("$") else STRUT + t, pos=pos, color=colour, **kw)


def says(c, x, y, what, pos="left"):
    """Where the points of a figure come from, with the right end of the words at (x, y)."""
    if what.split()[0] not in ("measured", "computed", "invented", "counted"):
        raise ValueError(f"{what}: the first word is measured, computed, counted or invented")
    c.text((x, y), STRUT + what, pos=pos, color="mutedtext", gap=0)


def cross(c, x, y, r=0.16, colour=WRONG, width=1.6):
    """The mark of a wrong thing."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def hook(c, x, y, r=0.2, colour=RIGHT, width=1.8):
    """The mark of a right thing."""
    c.path([(x - r, y), (x - 0.25 * r, y - 0.8 * r), (x + r, y + 0.9 * r)], color=colour, width=width)


# ---------------------------------------------------------------------------------------------- the three arrows
def _along(p, q):
    d = math.hypot(q[0] - p[0], q[1] - p[1])
    if d < 0.3:
        raise ValueError(f"an arrow of {d:.2f} cm is too short for its mark")
    return d, ((q[0] - p[0]) / d, (q[1] - p[1]) / d)


def flux(c, p, q, kind, width=1.2, colour=None):
    """The arrow of a flux from p to q: plain for momentum, wavy for heat, dots for molecules."""
    ink = colour or COLOUR[kind]
    d, u = _along(p, q)
    at = lambda s, t=0.0: (p[0] + s * u[0] - t * u[1], p[1] + s * u[1] + t * u[0])                # noqa: E731
    if kind == "momentum":
        c.path([p, q], color=ink, width=width, arrow="->")
    elif kind == "heat":
        end = max(d - 0.2, 0.05)
        n = max(round(end / 0.34), 1)
        c.path([at(end * i / (12 * n), 0.07 * math.sin(2 * math.pi * i / 12)) for i in range(12 * n + 1)] + [q], color=ink, width=width, arrow="->")
    else:
        end = d - 0.24
        n = max(round(end / 0.17), 1)
        for i in range(n):
            c.circle(at(end * i / n), 0.042, fill=ink, color=ink, width=0.3)
        c.path([at(d - 0.26), q], color=ink, width=width, arrow="->")


# ---------------------------------------------------------------------------------------------- what stands still
def hatch(c, x0, y0, x1, y1, step=0.22, colour=STILL, k=0.86, edge=True):
    """A wall, a film or a cake: an ochre box with slanted lines."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(colour, k), color=colour, width=0.8 if edge else 0.0, layer=BACK)
    w, h = x1 - x0, y1 - y0
    s = step
    while s < w + h - 1e-9:
        a = (x0 + s, y0) if s <= w else (x1, y0 + s - w)
        b = (x0, y0 + s) if s <= h else (x0 + s - h, y1)
        c.segment(a, b, color=tint(colour, 0.35), width=0.5)
        s += step


# ---------------------------------------------------------------------------------------------- the thin slice
def slice_(c, x, y, w, h, kind, profile=((0, 1), (1, 0.2)), names=("", ""), axis="", thin=(0.42, 0.62), dx=True, stays=None):
    """The slice of T2 with its lower left corner at (x, y). Below is the layer of the width w with a thin slice in it, and one arrow
    goes in and one goes out. Above stands the profile. `profile` is a list of points with both parts from 0 to 1, `names` are the
    words beside the left and the right end, `axis` is what the profile shows, and `stays` is a word inside the slice. Every use has
    the same places, so that the three laws look the same. Gives the function from the profile to the page."""
    ink = COLOUR[kind]
    low, high = y + 0.42 * h, y + h                                   # the layer lies below `low`, the profile above it
    c.polygon([(x, y), (x + w, y), (x + w, low), (x, low)], fill=tint(ink, 0.93), color=GREY, width=0.8, layer=BACK)
    a, b = x + thin[0] * w, x + thin[1] * w
    c.polygon([(a, y), (b, y), (b, low), (a, low)], fill=tint(ink, 0.72), color=ink, width=1.0, layer=FILL)
    m = (y + low) / 2
    flux(c, (x + 0.07 * w, m), (a - 0.04, m), kind)
    flux(c, (b + 0.04, m), (x + 0.93 * w, m), kind)
    if stays:
        words(c, (a + b) / 2, m, stays, layer=LABEL)
    if dx:
        c.arrow((a, y - 0.16), (b, y - 0.16), color="ink", width=0.7, both=True)
        c.text(((a + b) / 2, y - 0.16), r"$\Delta x$", pos="below", gap=3)
    put = lambda p: (x + p[0] * w, low + 0.12 * h + p[1] * 0.42 * h)                              # noqa: E731
    c.segment((x, low), (x, high), color=GREY, width=0.7)
    c.path([put(p) for p in profile], color=ink, width=1.7)
    for s in thin:
        near = [p for p in profile if p[0] <= s][-1]
        after = [p for p in profile if p[0] >= s][0]
        t = 0.0 if after[0] == near[0] else (s - near[0]) / (after[0] - near[0])
        c.segment((x + s * w, low), put((s, near[1] + t * (after[1] - near[1]))), color=GREY, width=0.6, dash="dashed")
    if names[0]:
        words(c, x - 0.1, put(profile[0])[1], names[0], pos="left", colour=ink)
    if names[1]:
        words(c, x + w + 0.1, put(profile[-1])[1], names[1], pos="right", colour=ink)
    if axis:
        words(c, x, high + 0.18, axis, pos="right", colour=ink)
    return put


# ---------------------------------------------------------------------------------------------- stages
def stage(c, x, y, w, h, name="", share=0.45, upper=WATER, lower=STILL, k=0.8):
    """One stage: a box with the light phase above and the heavy phase below, and its number."""
    m = y + share * h
    c.polygon([(x, y), (x + w, y), (x + w, m), (x, m)], fill=tint(lower, k), color=tint(lower, k), width=0.0, layer=BACK)
    c.polygon([(x, m), (x + w, m), (x + w, y + h), (x, y + h)], fill=tint(upper, k + 0.08), color=tint(upper, k), width=0.0, layer=BACK)
    c.segment((x, m), (x + w, m), color=GREY, width=0.7, dash="dashed")
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=None, color="ink", width=1.0, layer=MAIN)
    if name:
        words(c, x + w / 2, y + h / 2, name, layer=LABEL)


def pile(c, x, y, n, w=1.6, h=0.7, gap=0.45, first=1, up=WATER, down=STILL, names=True):
    """n stages in a pile, number `first` at the top. The light stream goes up on the right, the heavy stream comes down on the left.
    (x, y) is the lower left corner. Gives the lower left corner of each stage from the top."""
    out = [(x, y + (n - 1 - i) * (h + gap)) for i in range(n)]
    for i, (a, b) in enumerate(out):
        stage(c, a, b, w, h, str(first + i) if names else "", upper=up, lower=down)
        if i < n - 1:
            c.arrow((a + 0.25 * w, b), (a + 0.25 * w, b - gap), color=down, width=1.1)
            c.arrow((a + 0.75 * w, b - gap), (a + 0.75 * w, b), color=up, width=1.1)
    return out


# ---------------------------------------------------------------------------------------------- boxes with arrows
def box(c, x, y, w, h, lines, colour=GREY, strong=False, line=0.4):
    """An idea in a box with its middle at (x, y). lines is one string or a list of lines; one that starts with $ is math.
    Gives (x, y, w, h) for `link`."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=colour, width=1.4 if strong else 0.8,
                   fill=tint(colour, 0.8 if strong else 0.92))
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


__all__ = ["BACK", "COLOUR", "FILL", "GREY", "HEAT", "LABEL", "MAIN", "MARK", "MOLECULES", "MOMENTUM", "RIGHT", "STILL", "STRUT", "SUGAR", "WATER",
           "WRONG", "box", "cross", "flux", "hatch", "hook", "link", "page", "pile", "says", "slice_", "stage", "tint", "words"]
