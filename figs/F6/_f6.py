"""Shared by the figures of F6: the canvas in centimetres, the looks of the five kinds of numbers, the strip of the chapters, the
old page, the line of time and the empty chair (docs/plan/volumes/F6.md, Sections 3.2 and 10.4).

A number of the source is a blue filled dot, a number that we computed is a black line, a number of today is a green ring, a slip of
the source has an orange mark, and what nobody could know on that day is grey and dashed. A word or a form repeats each colour, so
that a figure reads in grey too.
"""

import csv

from chb.figlib import tint

SOURCE, TODAY, SLIP = "#1D4ED8", "#0F6868", "#B45309"
GREY, INK, WOOD = "#6B7280", "ink", "#7C5A3A"
CREAM = "#FBF3DF"                        # the ground of an old page
STRUT = r"\strut "                       # keeps the words of a row on one line

# the day or the year on which the reader stands in each chapter, and the one word that the chapter is about
WORDS = (("5000 years ago", "evidence"), ("about 300", "name"), ("1661", "page"), ("1772", "belief"), ("1774", "person"),
         ("1803", "number"), ("1860", "argument"), ("1858", "count"), ("1869", "order"), ("1856", "money"), ("1914", "doubt"),
         ("1915", "decision"), ("1920", "test"), ("today", "room"))


def canvas(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def dot(c, x, y, kind="source", r=0.09):
    """The mark of one number: "source" (blue, filled), "today" (green ring), "computed" (black, filled square) or "slip" (orange)."""
    if kind == "today":
        c.circle((x, y), r, color=TODAY, fill="white", width=1.5)
    elif kind == "computed":
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], color=INK, fill=INK, width=0.4)
    elif kind in ("source", "slip"):
        ink = SOURCE if kind == "source" else SLIP
        c.circle((x, y), r, color=ink, fill=ink, width=0.4)
    else:
        raise ValueError(f"no kind of number has the name {kind}")


def strip(c, x0, x1, top, lit, h=1.06):
    """The fourteen chapters in two rows of seven fields, from x0 to x1 and from top down. In each field stand the date and the one
    word of the chapter. lit is the number of the chapter in colour, or several of them. The fields before the first of them are
    black, because they are behind the reader, and the others are grey. Gives the middle of each field by its number."""
    lit = (lit,) if isinstance(lit, int) else tuple(lit)
    if not lit or not all(1 <= n <= 14 for n in lit):
        raise ValueError("a chapter of F6 has a number from 1 to 14")
    step, at = (x1 - x0) / 7, {}
    for k, (date, word) in enumerate(WORDS):
        n, on = k + 1, k + 1 in lit
        a, y = x0 + (k % 7) * step + 0.04, top - (k // 7) * (h + 0.1)
        b, colour = a + step - 0.08, SOURCE if on else GREY
        ink = SOURCE if on else INK if n < min(lit) else "mutedtext"
        c.rounded_rect(a, y - h, b, y, 0.1, color=colour, width=1.7 if on else 0.6, fill=tint(colour, 0.85 if on else 0.96))
        date = "3000 BCE" if n == 1 else date
        c.text(((a + b) / 2, y - 0.3 * h), STRUT + date, color=ink, size="footnotesize")
        c.text(((a + b) / 2, y - 0.7 * h), STRUT + (rf"\textbf{{{word}}}" if on else word), color=ink, size="footnotesize")
        at[n] = ((a + b) / 2, y - h / 2)
    return at


def page(c, x0, y0, x1, y1, lines, source="", marks=(), lead=0.52, size="", indent=0.35):
    """An old page: a cream sheet with a folded corner, typed lines from the top, and at the foot who, when and which page.

    lines is a list of strings, one for each printed line; None is an empty line. marks is a list of (line, colour) with the first
    line as 1: this line stands on a ground of that colour. The words are typed again, and the caption says so. Gives the height of
    the middle of each line by its number."""
    fold = 0.42
    c.polygon([(x0, y0), (x1, y0), (x1, y1 - fold), (x1 - fold, y1), (x0, y1)], color=WOOD, fill=CREAM, width=0.9)
    c.path([(x1 - fold, y1), (x1 - fold, y1 - fold), (x1, y1 - fold)], color=WOOD, width=0.9)
    ground, at = dict(marks), {}
    for k, line in enumerate(lines, 1):
        y = y1 - 0.5 - (k - 1) * lead
        at[k] = y
        if k in ground:
            c.polygon([(x0 + 0.12, y - 0.47 * lead), (x1 - 0.12 - (fold if k == 1 else 0), y - 0.47 * lead),
                       (x1 - 0.12 - (fold if k == 1 else 0), y + 0.47 * lead), (x0 + 0.12, y + 0.47 * lead)],
                      color=None, fill=tint(ground[k], 0.8))
        if line:
            c.text((x0 + indent, y), STRUT + line, pos="right", gap=0, color=INK, size=size)
    if source:
        c.segment((x0 + 0.3, y0 + 0.62), (x1 - 0.3, y0 + 0.62), color=WOOD, width=0.5)
        c.text((x1 - 0.3, y0 + 0.32), STRUT + source, pos="left", gap=0, color=GREY, size="footnotesize")
    if min(at.values(), default=y1) - 0.4 * lead < y0 + (0.62 if source else 0.1):
        raise ValueError("the page is too short for its lines")
    return at


def when(c, x0, x1, y, first, last, ticks=(), names=None, over=0.25):
    """A line of time from the year first at x0 to the year last at x1, at the height y. A year before our era is negative, and its
    number gets the letters BCE. names gives other words for a tick. Gives a function: at(year) is the place of a year."""
    scale = (x1 - x0) / (last - first)
    at = lambda year: x0 + (year - first) * scale
    c.path([(x0 - over, y), (x1 + over, y)], color=GREY, width=1.1, arrow="->")
    for t in ticks:
        c.segment((at(t), y - 0.09), (at(t), y + 0.09), color=GREY, width=1.0)
        word = (names or {}).get(t) or (f"{-t} BCE" if t < 0 else str(t))
        c.text((at(t), y - 0.36), STRUT + word, color=GREY, size="footnotesize")
    return at


def span(c, a, b, y, colour=GREY, h=0.26, known=True):
    """A bar for a date that is known only as a range. A range with no sure ends is dashed and has no ground."""
    c.rounded_rect(a, y - h / 2, b, y + h / 2, 0.08, color=colour, width=1.0, dash="solid" if known else "dashed",
                   fill=tint(colour, 0.7) if known else "white")


def chair(c, x, y, s=1.0, colour=WOOD, card=""):
    """An empty chair, seen from the front and a little from the side. Its feet stand at the height y with the middle at x, and it is
    2.1 s high. card puts a card with a name on the seat."""
    p = lambda u, v: (x + s * u, y + s * v)
    leg = lambda u0, v0, u1, v1: c.segment(p(u0, v0), p(u1, v1), color=colour, width=2.4)
    leg(-0.34, 0.28, -0.34, 2.1)                                   # the two posts of the back, down to the floor
    leg(0.42, 0.28, 0.42, 2.1)
    c.polygon([p(-0.34, 1.98), p(0.42, 1.98), p(0.42, 1.68), p(-0.34, 1.68)], color=colour, fill=tint(colour, 0.6), width=1.2)
    c.polygon([p(-0.34, 1.5), p(0.42, 1.5), p(0.42, 1.36), p(-0.34, 1.36)], color=colour, fill=tint(colour, 0.6), width=1.2)
    leg(-0.55, 0, -0.55, 0.86)
    leg(0.32, 0, 0.32, 0.86)
    c.polygon([p(-0.6, 0.86), p(0.38, 0.86), p(0.5, 1.1), p(-0.4, 1.1)], color=colour, fill=tint(colour, 0.75), width=1.4)
    if card:
        c.rounded_rect(x - 1.05 * s, y + 1.12 * s, x + 1.1 * s, y + 1.55 * s, 0.05, color=INK, width=0.8, fill="white")
        c.text((x + 0.02 * s, y + 1.335 * s), STRUT + card, size="footnotesize")


def today(c, x0, y0, x1, y1, words=(), lead=0.45, size="footnotesize"):
    """The box "What we know today": white, with a green line at the left."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, fill=tint(TODAY, 0.94))
    c.segment((x0, y0), (x0, y1), color=TODAY, width=2.6)
    for k, w in enumerate(words):
        c.text((x0 + 0.25, y1 - 0.32 - k * lead), STRUT + w, pos="right", gap=0, color=TODAY if k == 0 else INK, size=size)


def _cut(ring, k, limit, sign):
    """The part of a closed ring on one side of a line: coordinate k is at most (sign 1) or at least (sign -1) the limit."""
    out = []
    for p, q in zip(ring, ring[1:] + ring[:1], strict=True):
        a, b = sign * (limit - p[k]), sign * (limit - q[k])
        if a >= 0:
            out.append(p)
        if (a > 0 > b) or (a < 0 < b):
            t = a / (a - b)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def land(c, x, y, w, window=(-180, 180, -56, 78), stretch=1.0, fill="#ECE9E1"):
    """The land inside a window (west, east, south, north) in degrees, in a frame w wide with its lower left corner at (x, y).
    One degree of latitude is `stretch` times as long as one degree of longitude. Gives (a function from (lon, lat) to the
    page, the height of the frame)."""
    west, east, south, north = window
    k = w / (east - west)
    h = k * stretch * (north - south)

    def at(lon, lat):
        return x + k * (lon - west), y + k * stretch * (lat - south)

    rings = {}
    with open("data/F4/land-outline/extract/land.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rings.setdefault(r["ring"], []).append((float(r["lon"]), float(r["lat"])))
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, fill="#F1F7FB", color="muted", width=0.5)
    for ring in rings.values():
        ring = ring[:-1]
        for k_, limit, sign in ((0, west, -1), (0, east, 1), (1, south, -1), (1, north, 1)):
            ring = _cut(ring, k_, limit, sign) if ring else ring
        if len(ring) > 2:
            c.polygon([at(*p) for p in ring], fill=fill, color="muted", width=0.35)
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color="muted", width=0.6)
    return at, h


__all__ = ["CREAM", "GREY", "INK", "SLIP", "SOURCE", "STRUT", "TODAY", "WOOD", "WORDS", "canvas", "chair", "dot", "land", "page", "span",
           "strip", "tint", "today", "when"]
