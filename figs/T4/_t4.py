r"""Shared by the figures of T4: the page in centimetres, the four arrows of T1, flow sheets, and the account of one tonne.

    f = {"make": unit(c, 5, 4, "converter"), "cool": unit(c, 9, 4, "cooler")}
    stream(c, f["make"], f["cool"], n=1, says_=r"15 \% ammonia")
    tonne(c, 14, 4, "ammonia", goes_in=[("methane", "20.6 GJ")], out=[("carbon dioxide", "1.13 t")], source="computed from the equation")

Mass is blue-grey with a plain arrow, energy red and wavy, what goes round again violet with a double head, and what leaves for
good ochre with a bar (docs/plan/volumes/T4.md, section 1). The dotted orange line is the line of an account and nothing else.
A box has no scale: no figure of T4 gives a size from which one could build. aspect="auto" is for graphs.
The words of a figure go through TeX, so a percent sign has a backslash before it, in a raw string.
"""

import math

from chb.figlib import BACK, FILL, LABEL, MAIN, MARK, tint

MASS, ENERGY, ROUND, GONE = "#465B73", "#B91C1C", "#6D28D9", "#8F5B00"      # the four colours of T1
LINE = "#D9480F"                              # the dotted line round a part of the world, and nothing else
GREY = "#6B7280"
RIGHT, WRONG = "#0F6868", "#BE123C"
COLOUR = {"mass": MASS, "energy": ENERGY, "round": ROUND, "gone": GONE}
STRUT = r"\strut "                            # keeps the words of a row on one line
FIRST = ("measured", "computed", "invented", "counted", "claimed", "model", "drawn", "our")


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
    if what.split()[0].rstrip(",:") not in FIRST:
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


# ---------------------------------------------------------------------------------------------- flow sheets
def unit(c, x, y, lines, w=2.3, h=1.1, colour=GREY, strong=False):
    """One step of a plant as a box with its middle at (x, y). Gives (x, y, w, h) for `stream`."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.1, color=colour if strong else "ink", width=1.5 if strong else 1.0, fill=tint(colour, 0.8 if strong else 0.92))
    words(c, x, y, lines)
    return x, y, w, h


def diamond(c, x, y, n, colour="ink", r=0.25):
    """The number of a stream in its diamond."""
    c.polygon([(x - r, y), (x, y + r), (x + r, y), (x, y - r)], fill="#ffffff", color=colour, width=0.8, layer=MARK)
    c.text((x, y), str(n), pos="center", color=colour, gap=0)


def _edge(b, q):
    """The point where the line from the middle of the box b to the point q leaves the box."""
    x, y, w, h = b
    dx, dy = q[0] - x, q[1] - y
    t = min(w / 2 / abs(dx) if dx else 9e9, h / 2 / abs(dy) if dy else 9e9)
    return x + t * dx, y + t * dy


def stream(c, a, b, kind="mass", n=None, says_="", side=1, by=(), at=0.5):
    """An arrow from a to b. Each of them is a box of `unit` or a point (x, y). by lists the corners on the way. n is the number in the
    diamond, and says_ stands beside the longest piece: to the left of the way for side=1, or below it for side=-1."""
    first, last = by[0] if by else b[:2], by[-1] if by else a[:2]
    p = _edge(a, first) if len(a) == 4 else a
    q = _edge(b, last) if len(b) == 4 else b
    way = [p, *by, q]
    arrow(c, way, kind)
    i = max(range(len(way) - 1), key=lambda k: math.dist(way[k], way[k + 1]))
    s, e = way[i], way[i + 1]
    d = math.dist(s, e)
    m = (s[0] + at * (e[0] - s[0]), s[1] + at * (e[1] - s[1]))
    if n is not None:
        diamond(c, *m, n, COLOUR[kind])
    if says_:
        off = 0.45 if n is not None else 0.22
        nx, ny = -side * (e[1] - s[1]) / d, side * (e[0] - s[0]) / d
        if abs(nx) > 0.7:
            words(c, m[0] + off * nx, m[1], says_, pos="right" if nx > 0 else "left", colour=COLOUR[kind])
        else:
            lines = 1 if isinstance(says_, str) else len(says_)
            words(c, m[0], m[1] + (off + 0.2 * (lines - 1)) * ny, says_, colour=COLOUR[kind])
    return way


# ---------------------------------------------------------------------------------------------- the account of one tonne
def tonne(c, x, y, name, goes_in=(), out=(), heat="", source="", w=5.6, row=0.44):
    """The box "One tonne of ..." with its top middle at (x, y): what goes in, what comes out with it, the heat and the source.
    goes_in and out are lists of (what, how much). Gives the lowest y."""
    lines = [("in", a, b) for a, b in goes_in] + [("out", a, b) for a, b in out] + ([("heat", heat, "")] if heat else [])
    high = 0.75 + row * len(lines) + (row if source else 0) + 0.12
    c.rounded_rect(x - w / 2, y - high, x + w / 2, y, 0.12, color=MASS, width=1.1, fill="#ffffff")
    c.segment((x - w / 2, y - 0.62), (x + w / 2, y - 0.62), color=MASS, width=0.8)
    words(c, x, y - 0.32, "One tonne of " + name)
    before = ""
    for k, (kind, what, much) in enumerate(lines):
        yy = y - 0.62 - row * (k + 0.6)
        ink = {"in": MASS, "out": GONE, "heat": ENERGY}[kind]
        if kind != before:
            c.text((x - w / 2 + 0.12, yy), STRUT + kind, pos="right", color=ink, gap=0)
        c.text((x - w / 2 + 1.1, yy), STRUT + what, pos="right", gap=0)
        if much:
            c.text((x + w / 2 - 0.12, yy), STRUT + much, pos="left", gap=0)
        before = kind
    if source:
        says(c, x + w / 2 - 0.12, y - 0.62 - row * (len(lines) + 0.65), source)
    return y - high


# ---------------------------------------------------------------------------------------------- points of a graph
def dot(c, x, y, kind="measured", colour=MASS, r=2.6):
    """A point of a graph: filled when it was measured, an open ring when it is invented."""
    if kind not in ("measured", "invented"):
        raise ValueError(f"{kind}: a point is measured or invented")
    c.point((x, y), color=colour, hollow=kind == "invented", r=r)


__all__ = ["BACK", "COLOUR", "ENERGY", "FILL", "GONE", "GREY", "LABEL", "LINE", "MAIN", "MARK", "MASS", "RIGHT", "ROUND", "STRUT", "WRONG", "arrow", "cross", "diamond",
           "dot", "dotted_box", "hook", "page", "says", "stream", "tint", "tonne", "unit", "words"]
