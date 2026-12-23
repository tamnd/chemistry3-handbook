"""Shared by the figures of S15: the colours of the volume, the pocket scale, the bag, the open cup and the spoon, a table with a picture
in each cell, a map of ideas, a line of powers of ten and a time line.

The colours. The large number in front of a formula (it counts) is orange, and the small number inside (it builds) is blue. Each of them
has its place beside the formula too, so colour is never the only sign. The reagent that runs out has a dashed border. A line, a word or
an arrow that is not a thing is teal. All lengths are in centimetres on the page, after page().
"""

import math

from chb.figlib import FILL, tint

MARK = "#0F6868"                                 # a line or a word that is not a thing
GREY = "#6B7280"
COUNTS, BUILDS = "#B45309", "#1D4ED8"             # the coefficient, and the small number inside a formula
ONE, TWO = "#B45309", "#1D4ED8"                   # two kinds of things side by side: the small coin, the large coin
WATER = "#0369A1"
STRUT = r"\strut "


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


# ------------------------------------------------------------------------------------------------------------------ things
def pocket_scale(c, x, y, words, w=2.6):
    """A pocket scale with the middle of its foot at (x, y) and `words` on its display, such as "7.52 g". Gives the height of its pan."""
    c.rounded_rect(x - w / 2, y, x + w / 2, y + 0.66, 0.1, width=0.8, fill=tint("ink", 0.84))
    c.rounded_rect(x - w / 2 + 0.15, y + 0.66, x + w / 2 - 0.15, y + 0.78, 0.04, width=0.8, fill=tint("ink", 0.62))
    d = min(0.95, w / 2 - 0.15)
    c.rounded_rect(x - d, y + 0.1, x + d, y + 0.56, 0.05, width=0.5, fill="white")
    c.text((x, y + 0.33), STRUT + words)
    return y + 0.78


def bag(c, x, y, w=2.0, h=1.9, colour=ONE, open_top=False):
    """A bag that stands with the middle of its foot at (x, y), tied at its neck, or open at the top with a folded edge. Gives the height
    of its top."""
    if open_top:
        c.path([(x - 0.42 * w, y + h), (x - 0.5 * w, y + 0.3 * h), (x - 0.44 * w, y), (x + 0.44 * w, y), (x + 0.5 * w, y + 0.3 * h),
                (x + 0.42 * w, y + h)], closed=True, width=0.9, fill=tint(colour, 0.9))
        c.rounded_rect(x - 0.46 * w, y + 0.88 * h, x + 0.46 * w, y + h, 0.05, width=0.8, color=colour, fill=tint(colour, 0.72))
        return y + h
    knots = [(0.36, 0.0), (0.46, 0.06), (0.51, 0.24), (0.47, 0.48), (0.32, 0.68), (0.14, 0.77), (0.10, 0.82), (0.13, 0.88), (0.22, 1.0)]
    side = []
    for i in range(len(knots) - 1):               # a smooth line through the knots
        q = [knots[max(i - 1, 0)], knots[i], knots[i + 1], knots[min(i + 2, len(knots) - 1)]]
        for t in (0, 0.25, 0.5, 0.75):
            side.append(tuple(0.5 * (2 * q[1][d] + (q[2][d] - q[0][d]) * t + (2 * q[0][d] - 5 * q[1][d] + 4 * q[2][d] - q[3][d]) * t ** 2
                                     + (3 * q[1][d] - q[0][d] - 3 * q[2][d] + q[3][d]) * t ** 3) for d in (0, 1)))
    right = [(x + w * a, y + h * b) for a, b in [*side, knots[-1]]]
    left = [(2 * x - a, b) for a, b in reversed(right)]
    c.path(right + left, closed=True, width=0.9, fill=tint(colour, 0.88))
    c.path([(x - 0.12 * w, y + 0.81 * h), (x + 0.12 * w, y + 0.81 * h)], width=1.8, color=colour)
    return y + h


def coin(c, x, y, r=0.26, colour=ONE, words=""):
    """A coin that lies flat, seen from above, with its middle at (x, y)."""
    c.circle((x, y), r, width=0.7, fill=tint(colour, 0.6))
    c.circle((x, y), 0.74 * r, color=colour, width=0.45)
    if words:
        c.text((x, y), words, size="footnotesize")


def pile(c, x, y, n, w=0.62, h=0.13, colour=ONE):
    """n coins on each other, seen from the side, with the middle of the lowest at (x, y). Gives the height of the top."""
    for k in range(n):
        c.rounded_rect(x - w / 2, y + k * h, x + w / 2, y + (k + 1) * h, 0.03, width=0.5, fill=tint(colour, 0.62))
    return y + n * h


def open_cup(c, x, y, w=2.2, h=1.1, level=0.0, colour=WATER):
    """A wide low cup of glass with no lid, with the middle of its foot at (x, y). level is the height of the liquid as a part of h."""
    a, b = 0.42 * w, 0.5 * w                       # half of the width at the foot and at the edge
    if level:
        t = a + (b - a) * level
        c.path([(x - a, y), (x + a, y), (x + t, y + level * h), (x - t, y + level * h)], closed=True, color=None, fill=tint(colour, 0.72), layer=FILL)
        c.segment((x - t, y + level * h), (x + t, y + level * h), color=colour, width=0.8)
    c.path([(x - b, y + h), (x - a, y), (x + a, y), (x + b, y + h)], width=1.2)


def spoon(c, x, y, w=1.9, full=True, colour="#9CA3AF"):
    """A spoon from the side, with the middle of its bowl at (x, y) and the handle to the right. full puts a small heap of powder on it."""
    r = 0.24 * w
    if full:
        c.path([(x - 0.8 * r, y), (x - 0.4 * r, y + 0.42 * r), (x + 0.05 * r, y + 0.56 * r), (x + 0.5 * r, y + 0.36 * r), (x + 0.8 * r, y)],
               closed=True, width=0.5, fill=tint(colour, 0.6))
    bowl = [(x + r * math.cos(math.radians(a)), y + 0.55 * r * math.sin(math.radians(a))) for a in range(180, 361, 12)]
    c.path([*bowl, (x + r, y)], closed=True, width=0.8, fill=tint("ink", 0.8))
    c.path([(x + r, y), (x + 1.7 * r, y + 0.25 * r), (x + w * 0.24 + w * 0.76, y + 0.5 * r)], width=2.0)


def runs_out(c, x0, y0, x1, y1, colour="ink"):
    """The dashed border of the reagent that runs out."""
    c.rounded_rect(x0, y0, x1, y1, 0.1, color=colour, width=1.3, dash="dashed")


# ------------------------------------------------------------------------------------------------------------- tables and maps
def table(c, x, y, widths, rows, heads=None, high=0.8, head=0.55, colours=None):
    """A table with its upper left corner at (x, y). A cell is a word, a formula between dollars, None, or a function (c, x, y) that draws
    round the middle of the cell. high is the height of the rows, or a list. colours tints whole rows. Gives the y of the lower edge."""
    high = [high] * len(rows) if isinstance(high, int | float) else list(high)
    left = [x + sum(widths[:k]) for k in range(len(widths))]
    end, top = x + sum(widths), y

    def put(cell, u, v):
        if cell is None:
            return
        if callable(cell):
            cell(c, u, v)
        elif cell.startswith("$"):
            c.label((u, v), cell.strip("$"), pos="center")
        else:
            c.label((u, v), STRUT + cell, pos="center", math=False)

    if heads:
        c.path([(x, y), (end, y), (end, y - head), (x, y - head)], closed=True, color=None, fill=tint(GREY, 0.86), layer=FILL)
        for t, u, w in zip(heads, left, widths, strict=True):
            put(t, u + w / 2, y - head / 2)
        y -= head
    for k, (row, h) in enumerate(zip(rows, high, strict=True)):
        if colours and colours[k]:
            c.path([(x, y), (end, y), (end, y - h), (x, y - h)], closed=True, color=None, fill=tint(colours[k], 0.9), layer=FILL)
        for t, u, w in zip(row, left, widths, strict=True):
            put(t, u + w / 2, y - h / 2)
        y -= h
        c.segment((x, y), (end, y), color="muted", width=0.5)
    c.rounded_rect(x, y, end, top, 0.05, color="muted", width=0.8)
    return y


def box(c, x, y, w, h, lines, colour=GREY, strong=False, math_label=False):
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


def link(c, a, b, words="", side=1, colour=MARK, dash="solid", at=0.5):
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


def ideas(c, boxes, links):
    """A map of ideas. boxes is a dict name: (x, y, w, h, lines) or (x, y, w, h, lines, colour), links a list of (from, to),
    (from, to, words) or (from, to, words, side). Gives the dict of the boxes, for more arrows by hand."""
    at = {name: box(c, *b[:5], colour=b[5] if len(b) > 5 else GREY, strong=len(b) > 5) for name, b in boxes.items()}
    for a, b, *rest in links:
        link(c, at[a], at[b], *rest)
    return at


# ------------------------------------------------------------------------------------------------------------------ lines
def powers(c, x0, x1, y, a, b, every=1, plain=False, size=""):
    """A line of powers of ten from 10^a at x0 to 10^b at x1: one step of equal width for each zero. The number stands under every
    `every`-th mark, as a power, or as a plain number with plain=True (only from 0.001 to 1,000,000). Gives the function from a number to
    its x, so that x_of(2000) is the place of 2000."""
    def x_of(value):
        return x0 + (math.log10(value) - a) * (x1 - x0) / (b - a)

    c.path([(x0 - 0.25, y), (x1 + 0.35, y)], width=1.0, arrow="->")
    for n in range(a, b + 1):
        x = x0 + (n - a) * (x1 - x0) / (b - a)
        big = (n - a) % every == 0
        c.segment((x, y - (0.12 if big else 0.07)), (x, y + (0.12 if big else 0.07)), width=0.9 if big else 0.6)
        if big and plain:
            c.text((x, y - 0.14), f"{10 ** n:,}" if n >= 0 else f"{10.0 ** n:.{-n}f}", pos="below", gap=2, size=size)
        elif big:
            c.label((x, y - 0.14), f"10^{{{n}}}", pos="below", gap=2, size=size)
    return x_of


def timeline(c, x0, x1, y, first, last, events, step=50, reach=0.9):
    """A time line from the year `first` at x0 to `last` at x1, with a mark every `step` years. events is a list of (year, words) or
    (year, words, side, height): side is 1 for above and -1 for below, height the length of its thin line. Without them the events go above
    and below in turn. words is a string or a list of lines. Gives the function from a year to its x."""
    def x_of(year):
        return x0 + (year - first) * (x1 - x0) / (last - first)

    c.path([(x0 - 0.2, y), (x1 + 0.35, y)], width=1.2, arrow="->")
    for year in range(math.ceil(first / step) * step, last + 1, step):
        c.segment((x_of(year), y - 0.09), (x_of(year), y + 0.09), width=0.7)
    for k, (year, words, *rest) in enumerate(events):
        side = rest[0] if rest else (1 if k % 2 == 0 else -1)
        high = rest[1] if len(rest) > 1 else reach
        x, lines = x_of(year), [words] if isinstance(words, str) else words
        c.segment((x, y), (x, y + side * high), color=MARK, width=0.6)
        c.circle((x, y), 0.07, color=MARK, fill=MARK, width=0.4)
        rows = [str(year), *lines]
        for i, t in enumerate(rows):
            v = y + side * high + (0.38 * (len(rows) - 1 - i) + 0.2 if side > 0 else -0.38 * i - 0.2)
            c.text((x, v), STRUT + t, color=MARK if i == 0 else "ink")
    return x_of


__all__ = ["BUILDS", "COUNTS", "GREY", "MARK", "ONE", "STRUT", "TWO", "WATER", "bag", "box", "coin", "ideas", "link", "open_cup", "page",
           "pile", "pocket_scale", "powers", "runs_out", "spoon", "table", "timeline"]
