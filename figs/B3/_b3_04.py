"""Drawings and numbers shared by the figures of B3 Chapter 4, in centimetres (_b3.page).

    heavy(g), half(g), light(g)            the shares of the three kinds of DNA after g generations
    tube(c, 1.0, 1.0, 1.0, 3.0, {0.5: 1})  a tube with bands; 0 is the light place above, 1 the heavy one below
    rungs(c, 1.0, 2.0, 1.1, OLD, NEW)      a helix as two bars with its pairs; (x, y) is its lower left corner
    twist(c, 1.0, 1.0, 3.0, 0.4, OLD, NEW) a helix that stands, with a colour for each strand
    grow(c, 1.0, 4.0, 3.0, NEW)            a new strand as an arrow from its 5' end to its 3' end
    fork(c, 0.5, 13.0, 3.0)                a fork with both lanes

The numbers of the text are computed here once more, and a wrong one stops the figures.
"""

import math

from _b3 import DNA, EDGE, GREY, RNA, WATER, tint
from _b3_01 import words
from _b3_strand import end

OLD, NEW = DNA, "#8FA8E3"
IRON, HOLD = "#4D7C0F", "#0F6868"                 # the two magnesium ions are green, the enzymes teal
CUT, HELICASE = "#BE123C", "#B45309"


def heavy(g):
    return max(0.0, 2 ** (1 - g) - 1)


def half(g):
    return 2 - 2 ** (1 - g) if g < 1 else 2 ** (1 - g)


def light(g):
    return 1 - heavy(g) - half(g)


for _g, _want in ((1, 100), (2, 50), (3, 25), (4, 12.5)):
    assert abs(100 * half(_g) - _want) < 1e-9
assert [round(100 * heavy(g), 1) for g in (0.3, 0.7)] == [62.5, 23.1]
assert [round(100 * half(g), 1) for g in (1.5, 1.9, 2.5, 3.0, 4.1)] == [70.7, 53.6, 35.4, 25.0, 11.7]


def ink(share):
    """The colour of a band: the more DNA, the darker."""
    return tint(DNA, 0.82 * (1 - min(1.0, share) ** 0.7))


def level(y, h, where):
    """The height of a band in a tube with its floor at y; where is 0 for light and 1 for heavy."""
    return y + h * (0.72 - 0.42 * where)


def tube(c, x, y, w, h, bands, thick=0.24):
    """A tube with its floor at (x, y), the middle of the floor. bands gives a share for each place."""
    a, b = x - w / 2, x + w / 2
    c.polygon([(a, y + 0.3 * w), (a + 0.25 * w, y), (b - 0.25 * w, y), (b, y + 0.3 * w), (b, y + 0.9 * h), (a, y + 0.9 * h)], fill=tint(WATER, 0.45), color=None)
    for where, share in bands.items():
        if share > 0.004:
            v = level(y, h, where)
            c.polygon([(a + 0.03, v - thick / 2), (b - 0.03, v - thick / 2), (b - 0.03, v + thick / 2), (a + 0.03, v + thick / 2)], fill=ink(share), color=None)
    c.path([(a, y + h), (a, y + 0.3 * w), (a + 0.25 * w, y), (b - 0.25 * w, y), (b, y + 0.3 * w), (b, y + h)], color=EDGE, width=1.3)


def rungs(c, x, y, high, left, right, gap=0.3, n=5, width=3.4):
    """A helix as two bars. left and right are a colour or a list of colours for a strand of pieces, from below."""
    for k in range(n):
        v = y + high * (k + 0.5) / n
        c.segment((x, v), (x + gap, v), color="#B6BCC4", width=1.0)
    for u, inks in ((x, left), (x + gap, right)):
        inks = [inks] if isinstance(inks, str) else inks
        s = high / len(inks)
        for k, i in enumerate(inks):
            c.segment((u, y + k * s), (u, y + (k + 1) * s), color=i, width=width)


def twist(c, x, y, high, r, one, two, turns=2.0, width=2.6):
    """A double helix that stands on (x, y); r is its half width. Each strand has its own colour."""
    def at(u, shift):
        a = 2 * math.pi * turns * u + shift
        return (x + r * math.cos(a), y + high * u), math.sin(a)
    parts = []
    n = int(turns * 10.5)
    for k in range(n):
        u = (k + 0.5) / n
        parts.append((0.0, at(u, 0)[0], at(u, 2.5)[0], "#B6BCC4", 1.2))
    m = 20 * n
    for shift, colour in ((0, one), (2.5, two)):
        for k in range(m // 4):
            a, b = at(4 * k / m, shift), at(4 * (k + 1) / m, shift)
            parts.append(((a[1] + b[1]) / 2, a[0], b[0], colour, width))
    for _, a, b, colour, w in sorted(parts, key=lambda q: q[0]):
        c.segment(a, b, color=colour, width=w)


def grow(c, x0, x1, y, colour=NEW, thick=0.13, tip=0.34, wide=0.26):
    """A strand as a bar with a head at its 3' end, from the 5' end at x0 to the 3' end at x1."""
    s = 1 if x1 > x0 else -1
    if abs(x1 - x0) < 1.2 * tip:
        raise ValueError("the arrow is too short for its head")
    h = x1 - s * tip
    c.polygon([(x0, y - thick / 2), (h, y - thick / 2), (h, y - wide / 2), (x1, y), (h, y + wide / 2), (h, y + thick / 2), (x0, y + thick / 2)], fill=colour, color=None)


def bar(c, x0, x1, y, colour, thick=0.13):
    c.polygon([(x0, y - thick / 2), (x1, y - thick / 2), (x1, y + thick / 2), (x0, y + thick / 2)], fill=colour, color=None)


def teeth(c, x0, x1, y0, y1, step=0.22):
    """The pairs between two strands, as thin lines from y0 to y1."""
    n = max(1, round(abs(x1 - x0) / step))
    for k in range(n):
        x = min(x0, x1) + abs(x1 - x0) * (k + 0.5) / n
        c.segment((x, y0), (x, y1), color="#B6BCC4", width=0.9)


def ion(c, x, y, r=0.34, label=r"$\mathrm{Mg}^{2+}$"):
    c.circle((x, y), r, fill=tint(IRON, 0.55), color=IRON, width=1.0)
    if label:
        words(c, x, y, label)


def fork(c, far, tail, y, up=1.25, down=1.25, split=9.2, primer=0.55, gap=0.5, leading=True, pieces=((8.1, 5.0), (4.6, 1.5)), marks=True, slope=1.1, heads=True):
    """A fork: two bare templates from `far` to the point `split`, where the helix begins that goes on to `tail`. It moves
    towards `tail`. heads=False draws the new strands without heads and without their primers. pieces are the new strands of the lower lane, each from its 5' end (with a primer of RNA) to its 3' end."""
    s = 1 if tail > far else -1
    d = 0.16
    begin = RNA if heads else NEW

    def new(a, b, v):
        (grow if heads else bar)(c, a, b, v, NEW)
    teeth(c, split, tail, y - d, y + d)
    for k, v in ((1, up), (-1, -down)):
        c.path([(far, y + v), (split - s * slope, y + v), (split, y + k * d), (tail, y + k * d)], color=OLD, width=3.4)
    if leading:
        v = y + up - gap
        tip = split - s * (slope + 0.1)
        teeth(c, far, tip - s * 0.1, y + up - 0.05, v)
        bar(c, min(far, far + s * primer), max(far, far + s * primer), v, begin)
        new(far + s * primer, tip, v)
    v = y - down + gap
    for a, b in pieces:
        t = 1 if b > a else -1
        teeth(c, a, b - t * 0.1, y - down + 0.05, v)
        new(a + t * primer, b, v)
        bar(c, min(a, a + t * primer), max(a, a + t * primer), v, begin)
    if marks:
        side = "left" if s > 0 else "right"
        back = "right" if s > 0 else "left"
        end(c, far, y + up, "3", side)
        end(c, far, y - down, "5", side)
        end(c, tail, y + d + 0.05, "5", back)
        end(c, tail, y - d - 0.05, "3", back)


OXYGEN, PAIR = "#B91C1C", "#1D4ED8"


def atom(c, x, y, name, colour="ink", r=0.21):
    """The letter of an atom on a white ground, so that the bonds end before it."""
    c.circle((x, y), r, fill="white", color=None)
    words(c, x, y, name, colour=colour)


def bond(c, p, q, order=1, dash="solid", width=1.2, colour="#374151"):
    d = math.dist(p, q)
    n = (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
    for k in ((0,) if order == 1 else (-0.055, 0.055)):
        c.segment((p[0] + k * n[0], p[1] + k * n[1]), (q[0] + k * n[0], q[1] + k * n[1]), color=colour, width=width, dash=dash)


def pair(c, x, y, turn, r=0.05, wide=0.09):
    """A free pair of electrons; its two dots stand across the direction `turn`, in degrees."""
    t = math.radians(turn + 90)
    for k in (-1, 1):
        c.circle((x + k * wide * math.cos(t), y + k * wide * math.sin(t)), r, fill=PAIR, color=None)


def bent(c, p, q, bow, colour=PAIR, width=1.6):
    """A curved arrow for two electrons from p to q; it stands out by `bow` to the left of the way."""
    d = math.dist(p, q)
    n = (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
    m = ((p[0] + q[0]) / 2 + 2 * bow * n[0], (p[1] + q[1]) / 2 + 2 * bow * n[1])
    c.path([((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * m[0] + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * m[1] + t * t * q[1]) for t in (k / 24 for k in range(25))], color=colour, width=width, arrow="->")


def ring5(c, x, y, r=0.42, turn=90, colour="#475569"):
    """A sugar as a pentagon with one corner in the direction `turn`. Gives its corners."""
    pts = [(x + r * math.cos(math.radians(turn - 72 * k)), y + r * math.sin(math.radians(turn - 72 * k))) for k in range(5)]
    c.polygon(pts, fill="#E8EEF6", color=colour, width=1.2)
    return pts


def adding(c, x, y, ions=True, wrong=False, names=None):
    """The step that adds a letter: the O of the strand at (x, y), then in one line the first phosphorus, the oxygen that leaves
    and the other two phosphates. ions draws the two magnesium ions above; wrong turns the arrow at the base round. names gives a
    word for each of the three arrows: at the base, at phosphorus, at the bond that breaks."""
    o, p1, lo, p2, o2, p3 = (x, y), (x + 2.6, y), (x + 3.9, y), (x + 5.1, y), (x + 6.25, y), (x + 7.4, y)
    up = 1.05
    s = ring5(c, x - 1.45, y + 0.95, 0.5, 90)
    bond(c, s[3], (x - 1.75, y + 0.0))
    bond(c, s[2], o)
    words(c, x - 1.45, y + 1.75, "end of the strand", colour="mutedtext")
    bond(c, p1, lo)
    for a, b in ((lo, p2), (p2, o2), (o2, p3)):
        bond(c, a, b)
    for p in (p1, p2, p3):
        bond(c, p, (p[0], y + up))
        atom(c, p[0], y + up, r"$\mathrm{O}^-$", OXYGEN, 0.24)
        if p != p1:
            bond(c, p, (p[0], y - up), 2)
            atom(c, p[0], y - up, "O", OXYGEN)
    bond(c, p3, (p3[0] + 1.1, y))
    atom(c, p3[0] + 1.15, y, r"$\mathrm{O}^-$", OXYGEN, 0.26)
    bond(c, p1, (p1[0] - 0.75, y - 0.85), 2)
    atom(c, p1[0] - 0.75, y - 0.85, "O", OXYGEN)
    o5 = (p1[0] + 0.55, y - 0.95)
    bond(c, p1, o5)
    t = ring5(c, p1[0] + 1.35, y - 2.1, 0.5, 18)
    bond(c, o5, (p1[0] + 0.65, y - 1.6))
    bond(c, (p1[0] + 0.65, y - 1.6), t[3])
    atom(c, *o5, "O", OXYGEN)
    words(c, p1[0] + 2.0, y - 2.1, "sugar and base of the new letter", "right", "mutedtext")
    for a in (o, lo, o2):
        atom(c, *a, "O", OXYGEN)
    for p in (p1, p2, p3):
        atom(c, *p, "P", "#C2410C")
    pair(c, x + 0.3, y, 0)
    bent(c, (x + 0.42, y + 0.03), (p1[0] - 0.24, y + 0.06), 0.3)
    bent(c, ((p1[0] + lo[0]) / 2, y - 0.06), (lo[0] + 0.02, y - 0.24), -0.24)
    h, b = (x - 0.35, y - 1.0), (x - 0.35, y - 2.35)
    bond(c, o, h, dash="dashed", width=0.9)
    atom(c, *h, r"$\mathrm{H}^+$", r=0.25)
    c.rounded_rect(b[0] - 0.85, b[1] - 0.3, b[0] + 0.85, b[1] + 0.3, 0.14, fill=tint(HOLD, 0.8), color=HOLD, width=1.0)
    words(c, *b, "a base")
    pair(c, b[0], b[1] + 0.42, 90)
    if wrong:
        bent(c, (h[0] - 0.24, h[1] - 0.15), (b[0] - 0.12, b[1] + 0.5), 0.0 - 0.18)
    else:
        bent(c, (b[0] - 0.12, b[1] + 0.52), (h[0] - 0.24, h[1] - 0.15), 0.18)
    if ions:
        a, d = (x + 1.15, y + 1.55), (x + 4.0, y + 2.15)
        for q in (o, (p1[0], y + up)):
            bond(c, a, q, dash="dashed", width=0.9, colour=IRON)
        for p in (p1, p2, p3):
            bond(c, d, (p[0], y + up), dash="dashed", width=0.9, colour=IRON)
        ion(c, *a, 0.44)
        ion(c, *d, 0.44)
        atom(c, p1[0], y + up, r"$\mathrm{O}^-$", OXYGEN, 0.24)
        for p in (p2, p3):
            atom(c, p[0], y + up, r"$\mathrm{O}^-$", OXYGEN, 0.24)
        atom(c, *o, "O", OXYGEN)
    for word, q in zip(names or (), ((b[0] - 0.62, (h[1] + b[1]) / 2 + 0.05), (x + 1.35, y + 0.55), (lo[0] - 0.35, y - 0.55)), strict=False):
        words(c, *q, word)
    return {"p1": p1, "lo": lo, "p2": p2, "p3": p3, "o": o}


__all__ = ["CUT", "GREY", "HELICASE", "HOLD", "IRON", "NEW", "OLD", "OXYGEN", "PAIR", "adding", "atom", "bar", "bent", "bond", "fork", "grow", "half", "heavy", "ion", "level", "light", "pair", "ring5", "rungs", "teeth", "tube", "twist"]
