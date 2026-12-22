"""Shared by the figures of F2, Chapter 9: paper strips and plates, with a start line, a front, spots and a ruler.

A drawing is in centimetres of its own page. A strip has its own lengths in millimetres, and `k` is the number of
centimetres on the page for one millimetre of the strip. The places of the spots are drawn and not measured, unless a
figure reads them from data/.
"""

import math

from chb.figlib import tint

BLUE = "#1F5FA8"
YELLOW = "#D9A400"
GREEN = "#2E7D3A"
RED = "#B3262E"
VIOLET = "#6A3D8F"
PAPER = "#FAF4E6"          # dry paper
WET = "#E2E4DC"            # wet paper
EDGE = "#8A7F6A"           # the edge of a paper
PENCIL = "#6B6B6B"
WATER = "#2F6F9F"
ACCENT = "#A1381B"

# the strip of the chapter: ways from the start line, in mm
FRONT, LOW, HIGH = 52, 13, 36
assert LOW / FRONT == 0.25 and round(HIGH / FRONT, 2) == 0.69


def page(c, w, h):
    """The canvas in centimetres, at print size."""
    c.view(0, 2.54 * w, 0, 2.54 * h)


def oval(c, at, rx, ry, n=48, **kw):
    kw.setdefault("closed", True)
    c.path([(at[0] + rx * math.cos(2 * math.pi * i / n), at[1] + ry * math.sin(2 * math.pi * i / n)) for i in range(n)], **kw)


def spot(c, at, colour, rx=0.2, ry=None, layers=4, faint=0.0):
    """A spot of colour whose edge is soft. faint = 0 is a full spot, and 1 is none."""
    ry = ry or rx
    for i in range(layers):
        u = 1 - i / layers
        k = 0.72 - 0.6 * (i + 1) / layers
        oval(c, at, rx * u, ry * u, color=None, fill=tint(colour, k + (1 - k) * faint))


def tail(c, at, colour, rx, ry, down, faint=0.0):
    """A spot with a tail that goes `down` below its middle."""
    n = 14
    for i in range(n):
        u = 1 - i / n
        w = rx * (1 - 0.45 * u)
        oval(c, (at[0], at[1] - down * u), w, 0.8 * ry, color=None, fill=tint(colour, min(0.93, 0.35 + 0.55 * u + 0.4 * faint)))
    spot(c, at, colour, rx, ry, faint=faint)


def strip(c, at, k, w=20, h=90, start=20, front=None, spots=(), wet=True, pencil=True, mark=True, wave=0.0, dry=PAPER, damp=WET):
    """A strip of paper with its lower left corner at `at`. Gives a function from (x, y) in mm, x from the left edge and
    y from the start line, to the page. A spot is (x, y, colour) or (x, y, colour, radius) with the radius in mm."""
    x0, y0 = at

    def p(x, y):
        return (x0 + k * x, y0 + k * (start + y))

    c.path([(x0, y0), (x0 + k * w, y0), (x0 + k * w, y0 + k * h), (x0, y0 + k * h)], closed=True, fill=dry, color=EDGE, width=0.8)
    if wet and front is not None:
        top = [p(w * i / 24, front + wave * math.sin(3.1 * i / 4)) for i in range(25)]
        c.path([(x0 + 0.012, y0 + 0.012), (x0 + k * w - 0.012, y0 + 0.012), *reversed([(min(max(a, x0 + 0.012), x0 + k * w - 0.012), b) for a, b in top])],
               closed=True, fill=damp, color=None)
        if mark:
            c.path(top, color=WATER, width=1.0, dash="dashed")
    if pencil:
        c.segment(p(0.06 * w, 0), p(0.94 * w, 0), color=PENCIL, width=0.9)
    for s in spots:
        r = s[3] if len(s) > 3 else 3.2
        spot(c, p(s[0], s[1]), s[2], k * r, k * 0.85 * r)
    return p


def glass(c, x, y, w, h, water=0.0, liquid=WATER, k=0.75):
    """A glass in section, open at the top, with its floor at y and its middle at x. water is the height of the liquid."""
    if water:
        c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + water), (x - w / 2, y + water)], closed=True, fill=tint(liquid, k), color=None)
        c.segment((x - w / 2, y + water), (x + w / 2, y + water), color=liquid, width=0.8)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.3)


def ruler(c, x, y0, k, length=60, w=0.72, side=1, every=10, labels=True):
    """A ruler that stands on its zero at y0, with a tick at each mm. side = 1 has the ticks on the left edge."""
    low = y0 - 3 * k
    c.path([(x, low), (x + side * w, low), (x + side * w, y0 + k * (length + 3)), (x, y0 + k * (length + 3))], closed=True, fill="#F4ECD2", color=EDGE, width=0.7)
    for i in range(length + 1):
        r = 0.26 if i % 10 == 0 else 0.17 if i % 5 == 0 else 0.1
        c.segment((x, y0 + k * i), (x + side * r, y0 + k * i), width=0.8 if i % 10 == 0 else 0.45)
        if labels and i % every == 0:
            c.text((x + side * (w - 0.07), y0 + k * i), str(i), pos="left" if side > 0 else "right", gap=0, size="scriptsize")


def span(c, x, y0, y1, words="", color="ink", side=-1, size="footnotesize"):
    """A length between two heights, with an arrow head at each end."""
    c.path([(x, y0), (x, y1)], color=color, width=0.9, arrow="<->")
    if words:
        c.text((x + side * 0.12, (y0 + y1) / 2), words, pos="left" if side < 0 else "right", gap=0, size=size, color=color)


def note(c, p, q, words, pos="right", size="footnotesize", color="ink"):
    """Words at p with a thin line to q."""
    c.segment(p, q, color="muted", width=0.6)
    c.text(p, words, pos=pos, gap=2, size=size, color=color)
