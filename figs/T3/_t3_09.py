"""The numbers and the drawings of T3, Chapter 9: gates in a wall, beads and chains, cards with a warning, walls of dots and the
four fields of a test. A test answers with a rate of error, and the chapter never names a substance as an example of strong harm.

Each number is computed here, and an `assert` compares it with the text.
"""

import math

from _t3 import GREY, MARK, WRONG, cross, hook, tint, words
from _t3_numbers import ALL, READY, RULE_CLEARS, RULE_RIGHT, RULE_YES, SIGNS, right_alarms
from chb.figlib import BACK, FILL, MAIN

GATE = "#475569"                                      # the wall with its gates
SMALL, CHAIN = "#1F6FB8", "#8F5B00"                   # a small molecule that passes, a chain that stays outside
ASK = "#6D28D9"                                       # the colour of a question, never of a verdict


# ------------------------------------------------------------------------------------------ the value of a yes
def two_in_a_row(finds):
    """Two tests, each with the same share found, run so that a substance must pass both. The share found by the pair, if the two
    errors are independent."""
    return finds * finds


def rule_of_three(n):
    """Zero harmful found in n tries: the share that could still be there, as an upper end at about 95 percent confidence. The quick
    form is 3/n; the exact form solves (1 - p)^n = 0.05."""
    return 3 / n, 1 - 0.05 ** (1 / n)


# the test of 9.4: finds 80 of 100, clears 80 of 100
FINDS, CLEARS = 0.80, 0.80
assert round(100 * right_alarms(FINDS, CLEARS, 0.10), 1) == 30.8     # one in ten harmful: a yes is worth 31 percent
assert round(100 * (CLEARS * 0.9) / (CLEARS * 0.9 + (1 - FINDS) * 0.1), 1) == 97.3   # a no is worth 97 percent
assert round(100 * right_alarms(FINDS, CLEARS, 0.02), 1) == 7.5      # two in a hundred: 7.5 percent
assert round(100 * right_alarms(0.90, 0.95, 0.10), 1) == 66.7        # a better test
assert round(two_in_a_row(0.80), 2) == 0.64                          # two in a row find 64 of 100
# zero found, the upper end of what could be there
assert [round(100 * rule_of_three(n)[1], 1) for n in (20, 50, 100)] == [13.9, 5.8, 3.0]
assert [round(100 * rule_of_three(n)[0], 1) for n in (20, 50, 100)] == [15.0, 6.0, 3.0]
# the rule of Table F, once more here so a figure can show it
assert (RULE_YES, RULE_RIGHT) == (387, 263) and ALL - READY == 699


def value_curve(finds=FINDS, clears=CLEARS):
    """A function from the share of harmful substances to the share of the alarms that are right."""
    return lambda s: right_alarms(finds, clears, s)


# ------------------------------------------------------------------------------------------ a wall with gates, beads and chains
def wall_with_gates(c, x, top, bottom, gaps, width=0.26, gap=0.34):
    """An upright wall at x from `bottom` to `top`, with openings centred on the heights in `gaps`. Gives the list of the open
    spans (low, high) so that a caller can send a bead through one."""
    spans, lo = [], bottom
    for g in sorted(gaps):
        c.polygon([(x - width / 2, lo), (x + width / 2, lo), (x + width / 2, g - gap / 2), (x - width / 2, g - gap / 2)],
                  fill=tint(GATE, 0.5), color=GATE, width=0.8, layer=FILL)
        spans.append((g - gap / 2, g + gap / 2))
        lo = g + gap / 2
    c.polygon([(x - width / 2, lo), (x + width / 2, lo), (x + width / 2, top), (x - width / 2, top)],
              fill=tint(GATE, 0.5), color=GATE, width=0.8, layer=FILL)
    return spans


def bead(c, x, y, r=0.12, colour=SMALL, ring=False):
    """One small molecule as a filled dot, or as a ring when it is drawn only as an outline."""
    c.circle((x, y), r, fill=None if ring else colour, color=colour, width=1.0, layer=MARK)


def chain(c, x, y, n=5, r=0.11, step=0.26, colour=CHAIN, angle=0.0):
    """A string of `n` beads of one colour, its first bead at (x, y), laid along `angle` in radians. A chain of beads is too large
    to pass a narrow gate."""
    ux, uy = math.cos(angle), math.sin(angle)
    pts = [(x + i * step * ux, y + i * step * uy) for i in range(n)]
    for a, b in zip(pts, pts[1:]):
        c.segment(a, b, color=colour, width=1.4, layer=MARK)
    for p in pts:
        c.circle(p, r, fill=colour, color=colour, width=0.8, layer=MAIN)
    return pts


# ------------------------------------------------------------------------------------------ a card with a general warning
def alert_card(c, x, y, shape, w=1.6, h=1.9):
    """A card with a general shape and the word "ask". The shape is a plain outline, never a real group, so that the card warns
    without naming a harm. shape is "ring", "branch", "double" or "tail"."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=GREY, width=1.0, fill="#FFFFFF")
    cx, cy = x, y + 0.2
    if shape == "ring":
        c.circle((cx, cy), 0.34, fill=None, color="ink", width=1.4)
    elif shape == "branch":
        for a in (90, 210, 330):
            c.segment((cx, cy), (cx + 0.4 * math.cos(math.radians(a)), cy + 0.4 * math.sin(math.radians(a))), color="ink", width=1.4)
    elif shape == "double":
        c.segment((cx - 0.4, cy - 0.06), (cx + 0.4, cy - 0.06), color="ink", width=1.4)
        c.segment((cx - 0.4, cy + 0.06), (cx + 0.4, cy + 0.06), color="ink", width=1.4)
    else:                                                            # a tail of three beads
        for i in range(3):
            c.circle((cx - 0.3 + 0.3 * i, cy), 0.1, fill="ink", color="ink", width=0.6)
        c.segment((cx - 0.3, cy), (cx + 0.3, cy), color="ink", width=1.0)
    words(c, x, y - h / 2 + 0.3, "ask", colour=ASK)
    return x, y - h / 2


# ------------------------------------------------------------------------------------------ the four fields of a test
def four_fields(c, x, y, labels, counts=None, cell=1.5):
    """The two-by-two table of a test: the truth across the top, the answer down the side. labels is (truth0, truth1, say0, say1).
    counts, if given, is (tn, fp, fn, tp) and is written into the cells with a hook for the right ones and a cross for the wrong."""
    t0, t1, s0, s1 = labels
    c.rect(x, y, x + 2 * cell, y + 2 * cell, color="ink", width=1.0, fill=None) if hasattr(c, "rect") else None
    for i in range(3):
        c.segment((x + i * cell, y), (x + i * cell, y + 2 * cell), color=GREY, width=0.8)
        c.segment((x, y + i * cell), (x + 2 * cell, y + i * cell), color=GREY, width=0.8)
    words(c, x + 0.5 * cell, y + 2 * cell + 0.3, t0)
    words(c, x + 1.5 * cell, y + 2 * cell + 0.3, t1)
    words(c, x - 0.3, y + 1.5 * cell, s0, pos="left")
    words(c, x - 0.3, y + 0.5 * cell, s1, pos="left")
    if counts:
        tn, fp, fn, tp = counts
        # columns: 0 = harmful, 1 = not; rows: 1 (top) = said harmful, 0 (bottom) = said not
        spots = [(0, 1, tp, True), (1, 1, fp, False), (0, 0, fn, False), (1, 0, tn, True)]
        for col, row, n, right in spots:
            cx, cy = x + (col + 0.5) * cell, y + (row + 0.5) * cell
            words(c, cx, cy + 0.22, str(n))
            if right:
                hook(c, cx, cy - 0.26, r=0.12)
            else:
                cross(c, cx, cy - 0.28, r=0.12, colour=WRONG, width=1.2)


# ------------------------------------------------------------------------------------------ a wall of a thousand dots
def thousand(c, x, y, harmful, found, false_alarm, cols=50, step=0.2, r=0.07):
    """A thousand marks in rows: harmful ones as filled dots, harmless as rings; a ring round a mark means the test said yes.
    harmful, found (of the harmful) and false_alarm (of the harmless) are counts. Gives the lowest y used."""
    n = 1000

    def place(k):
        return x + (k % cols) * step, y - (k // cols) * step

    # Scatter the harmful marks, the missed ones and the false alarms through the grid with a fixed
    # shuffle, so the alarm rings neither clump into a band nor line up into stripes.
    order = list(range(n))
    s = 2026
    for i in range(n - 1, 0, -1):
        s = (1103515245 * s + 12345) & 0x7fffffff
        j = s % (i + 1)
        order[i], order[j] = order[j], order[i]
    harm_set = set(order[:harmful])
    missed = set(order[:harmful - found])                    # a subset of the harmful
    false_set = set(order[harmful:harmful + false_alarm])
    for k in range(n):
        p = place(k)
        is_harm = k in harm_set
        c.circle(p, r, fill="ink" if is_harm else None, color="ink", width=0.7)
        said_yes = (is_harm and k not in missed) or (not is_harm and k in false_set)
        if said_yes:
            c.circle(p, r + 0.028, fill=None, color=ASK, width=0.9, layer=MARK)
    return y - ((n - 1) // cols) * step


class Paper:
    """The frame of a graph: x and y in centimetres of the page, the ranges, log scales on wish. A copy for this chapter, so that the
    shared helpers are not touched."""

    def __init__(self, c, x, y, xr, yr, xlog=False, ylog=False):
        self.c, self.x, self.y, self.xr, self.yr, self.xlog, self.ylog = c, x, y, xr, yr, xlog, ylog

    @staticmethod
    def _part(v, r, log):
        return (math.log10(v) - math.log10(r[0])) / (math.log10(r[1]) - math.log10(r[0])) if log else (v - r[0]) / (r[1] - r[0])

    def at(self, u, v):
        return (self.x[0] + self._part(u, self.xr, self.xlog) * (self.x[1] - self.x[0]),
                self.y[0] + self._part(v, self.yr, self.ylog) * (self.y[1] - self.y[0]))

    def bottom(self, ticks, says="", names=None, grid=False):
        c = self.c
        c.segment((self.x[0], self.y[0]), (self.x[1], self.y[0]), width=0.8)
        for i, t in enumerate(ticks):
            p = self.at(t, self.yr[0])
            c.segment(p, (p[0], p[1] - 0.1), width=0.8)
            if grid:
                c.segment(p, (p[0], self.y[1]), color="light", width=0.5)
            c.text((p[0], p[1] - 0.12), (names[i] if names else f"{t:g}"), pos="below", size="small", gap=0)
        if says:
            c.text(((self.x[0] + self.x[1]) / 2, self.y[0] - 0.55), says, pos="below", size="small", gap=0)

    def left(self, ticks, says="", names=None, grid=False):
        c = self.c
        c.segment((self.x[0], self.y[0]), (self.x[0], self.y[1]), width=0.8)
        for i, t in enumerate(ticks):
            p = self.at(self.xr[0], t)
            c.segment(p, (p[0] - 0.1, p[1]), width=0.8)
            if grid:
                c.segment(p, (self.x[1], p[1]), color="light", width=0.5)
            c.text((p[0] - 0.14, p[1]), (names[i] if names else f"{t:g}"), pos="left", size="small", gap=0)
        if says:
            c.text((self.x[0] - 0.1, self.y[1] + 0.3), says, pos="right", size="small", gap=0)

    def line(self, f, n=120, colour=ASK, width=1.4, dash="solid"):
        pts = []
        for i in range(n + 1):
            u = self.xr[0] + (self.xr[1] - self.xr[0]) * i / n
            pts.append(self.at(u, f(u)))
        self.c.path(pts, color=colour, width=width, dash=dash)


__all__ = ["ALL", "ASK", "BACK", "CHAIN", "FILL", "FINDS", "CLEARS", "GATE", "MAIN", "MARK", "Paper", "READY", "RULE_CLEARS",
           "RULE_RIGHT", "RULE_YES", "SIGNS", "SMALL", "alert_card", "bead", "chain", "four_fields", "right_alarms",
           "rule_of_three", "thousand", "two_in_a_row", "value_curve", "wall_with_gates"]
