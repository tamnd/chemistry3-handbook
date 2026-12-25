"""Drawings shared by the figures of B3 Chapter 1, in centimetres (_b3.page).

    glass(c, 2.0, 1.0)                     a glass with a clear liquid; (x, y) is the middle of its floor
    chain(c, 1.0, 3.0, 2.4, PROTEIN)       a protein as a thread with beads
    helix(c, 1.0, 3.0, 2.4)                two strands of DNA from the side; one=True draws a single thread of RNA
    sugars(c, 1.0, 3.0, 4)                 a chain of sugar rings
    scissors(c, 3.0, 3.0)                  an enzyme that cuts
    phage(c, 3.0, 3.0, 1.0)                a phage; (x, y) is the point where its tail touches the cell
    cell(c, 3.0, 3.0, 3.0, 1.2)            a cell; (x, y) is its middle
    at = plot(c, 1.5, 1.0, 8, 4, (0, 10), (0, 1), [0, 5, 10], [0, 1], "x", "y")
"""

import math

from _b3 import DNA, EDGE, GREY, PHOSPHORUS, PROTEIN, RNA, STRUT, SULFUR, WATER, tint

SUGAR_CHAIN = "#8A6D1F"


def words(c, x, y, text, pos="center", colour="ink", gap=0, **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, pos=pos, color=colour, gap=gap, **kw)


def lines(c, x, y, rows, pos="center", colour="ink", line=0.42):
    """Lines of words under each other; the first one has its middle at y."""
    for k, t in enumerate(rows):
        words(c, x, y - k * line, t, pos, colour)


def panel(c, x0, y0, x1, y1, colour=GREY, pale=0.95, width=0.8):
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=tint(colour, pale), color=colour, width=width)


def glass(c, x, y, w=1.6, h=2.0, level=0.62, fill=WATER):
    """A glass with a clear liquid; (x, y) is the middle of its floor."""
    a, b, v = x - w / 2, x + w / 2, y + level * h
    c.polygon([(a, y), (b, y), (b, v), (a, v)], fill=tint(fill, 0.35), color=None)
    c.segment((a, v), (b, v), color="#7FB0D3", width=1.0)
    c.path([(a - 0.08, y + h), (a, y + h - 0.1), (a, y), (b, y), (b, y + h - 0.1), (b + 0.08, y + h)], color=EDGE, width=1.3)


def wave(x, y, w, high, turns, phase=0.0, n=60):
    return [(x + w * k / n, y + high * math.sin(2 * math.pi * turns * k / n + phase)) for k in range(n + 1)]


def chain(c, x, y, w, colour=PROTEIN, n=9, r=0.12, high=0.16):
    """A protein as a thread with n beads, from x to x + w."""
    pts = wave(x, y, w, high, 1.5)
    c.path(pts, color=colour, width=1.2)
    for k in range(n):
        p = pts[round(k * 60 / (n - 1))]
        c.circle(p, r, fill=tint(colour, (0.1, 0.55, 0.8)[k * k % 3]), color=colour, width=0.7)


def helix(c, x, y, w, one=False, high=0.2, turns=None, colour=None, width=1.6):
    """DNA from the side, two strands with their pairs; one=True is a single thread of RNA."""
    turns = turns or w / 1.0
    ink = colour or (RNA if one else DNA)
    if one:
        c.path(wave(x, y, w, high, turns), color=ink, width=width)
        for k in range(int(6 * turns)):
            u = (k + 0.5) / (6 * turns)
            v = y + high * math.sin(2 * math.pi * turns * u)
            c.segment((x + w * u, v), (x + w * u, v + 0.16), color=tint(ink, 0.3), width=1.0)
        return
    for k in range(int(6 * turns)):
        u = (k + 0.5) / (6 * turns)
        a = 2 * math.pi * turns * u
        c.segment((x + w * u, y + high * math.sin(a)), (x + w * u, y + high * math.sin(a + 2.3)), color=tint(ink, 0.5), width=1.0)
    c.path(wave(x, y, w, high, turns), color=ink, width=width)
    c.path(wave(x, y, w, high, turns, 2.3), color=tint(ink, 0.35), width=width)


def ring(c, x, y, r=0.2, colour=SUGAR_CHAIN, pale=0.7):
    c.polygon([(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)], fill=tint(colour, pale), color=colour, width=0.8)


def sugars(c, x, y, n, step=0.58, r=0.2):
    """A chain of n sugar rings; x is the middle of the first one."""
    c.segment((x, y), (x + (n - 1) * step, y), color=SUGAR_CHAIN, width=1.2)
    for k in range(n):
        ring(c, x + k * step, y, r)


def fat(c, x, y, w=1.6):
    """A fat: a small head and three long tails."""
    for d in (-0.14, 0.0, 0.14):
        c.path([(x + 0.12 + (w - 0.12) * k / 8, y + d + (0.05 if k % 2 else 0)) for k in range(9)], color="#A16207", width=1.0)
    c.circle((x + 0.1, y), 0.17, fill="#FCD34D", color="#A16207", width=0.8)


def scissors(c, x, y, s=0.5, turn=90, colour=EDGE):
    """Scissors with their point at (x, y); turn is the direction in which they cut, in degrees."""
    t = math.radians(turn)
    def at(u, v):
        return x + s * (u * math.cos(t) - v * math.sin(t)), y + s * (u * math.sin(t) + v * math.cos(t))
    for d in (1, -1):
        c.segment(at(0, 0.18 * d), at(-0.95, -0.16 * d), color=colour, width=1.5)
        c.circle(at(-1.13, -0.24 * d), 0.17 * s, fill="white", color=colour, width=1.3)


def star(c, x, y, colour, r=0.13):
    """The mark of a radioactive label."""
    c.polygon([(x + (r if k % 2 == 0 else 0.45 * r) * math.sin(math.pi * k / 5), y + (r if k % 2 == 0 else 0.45 * r) * math.cos(math.pi * k / 5)) for k in range(10)], fill=colour, color="#78350F", width=0.5)


def phage(c, x, y, s=1.0, coat=False, thread=False, full=True, small=False):
    """A phage that sits on a cell; (x, y) is the point where the tail touches. coat and thread carry a label; full=False is an empty coat."""
    ink = PROTEIN
    head = [(0, 0.95), (0.42, 1.15), (0.42, 1.7), (0, 1.95), (-0.42, 1.7), (-0.42, 1.15)]
    c.polygon([(x + s * a, y + s * b) for a, b in head], fill=tint(ink, 0.85 if full else 0.97), color=ink, width=1.4)
    c.polygon([(x - 0.09 * s, y + 0.12 * s), (x + 0.09 * s, y + 0.12 * s), (x + 0.09 * s, y + 0.97 * s), (x - 0.09 * s, y + 0.97 * s)], fill=tint(ink, 0.55), color=ink, width=0.9)
    for d in (1, -1):
        for u, v in ((0.38, 0.5), (0.6, 0.38)):
            c.path([(x + d * 0.09 * s, y + 0.15 * s), (x + d * u * s, y + v * s), (x + d * (u + 0.13) * s, y)], color=ink, width=0.9)
    if full:
        c.path([(x + s * (0.27 * math.sin(2.1 * k / 3) * (1 if k % 2 else 0.95)), y + s * (1.2 + 0.5 * k / 22)) for k in range(23)], color=DNA, width=1.3 if not small else 1.0)
    r = 0.13 * max(0.75, s)
    if coat:
        for a, b in ((0.42, 1.42), (-0.42, 1.42), (0, 1.95)):
            star(c, x + s * a, y + s * b, SULFUR, r)
    if thread:
        for a, b in ((0.12, 1.6), (-0.13, 1.3)):
            star(c, x + s * a, y + s * b, PHOSPHORUS, r)


def cell(c, x, y, w, h):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.45 * h, fill="#F1F5E8", color="#64748B", width=1.4)


def plot(c, x, y, w, h, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=True, xwords=None, ywords=None):
    """The frame of a graph with its corner at (x, y). Gives a function from numbers to places."""
    def at(a, b):
        return x + w * (a - xs[0]) / (xs[1] - xs[0]), y + h * (b - ys[0]) / (ys[1] - ys[0])
    for k, a in enumerate(xticks):
        p = at(a, ys[0])
        c.segment(p, (p[0], p[1] - 0.1), color=EDGE, width=0.8)
        words(c, p[0], p[1] - 0.12, (xwords or [f"{a:g}" for a in xticks])[k], "below", gap=1)
    for k, b in enumerate(yticks):
        p = at(xs[0], b)
        if grid and b != ys[0]:
            c.segment(p, (x + w, p[1]), color="#E2E5E9", width=0.6)
        c.segment(p, (p[0] - 0.1, p[1]), color=EDGE, width=0.8)
        words(c, p[0] - 0.12, p[1], (ywords or [f"{b:g}" for b in yticks])[k], "left", gap=1)
    c.path([(x, y + h), (x, y), (x + w, y)], color=EDGE, width=1.0)
    if xlabel:
        words(c, x + w, y - 0.75, xlabel, "left")
    if ylabel:
        words(c, x - 0.1, y + h + 0.32, ylabel, "right")
    return at


__all__ = ["SUGAR_CHAIN", "cell", "chain", "fat", "glass", "helix", "lines", "panel", "phage", "plot", "ring", "scissors", "star", "sugars", "wave", "words"]
