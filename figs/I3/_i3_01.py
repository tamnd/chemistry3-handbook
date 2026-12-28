"""Shared by the figures of I3, Chapter 1: ferrocene from its distances in the gas, the tied drawing, rings from above, and the dish of crystals.

    draw(c, (3.0, 3.0), sandwich(), turn=20, tilt=12, scale=0.8)
    tied(c, (3.0, 3.0), 0.8)                 # the first drawing: iron with one line to each ring
    ring_above(c, (3.0, 3.0), 1.2, 0)        # a ring of five from above, corner up for 0 degrees

Iron to carbon 206.4 pm and carbon to carbon 144.0 pm are measured in the gas; the rest follows with a triangle. Run the file to check it.
"""

import math
import random

from _i3 import EDGE, HYDROGEN, SHORE, bold, say
from _i3_cloud import LOBES, PART, lobe
from _i3_complex import Mol, seen, unit
from chb.figlib import tint

FAR, SIDE, OUT = 2.064, 1.440, 1.08                                     # iron to carbon, carbon to carbon, carbon to hydrogen (typical), in angstroms
WIDE = SIDE / (2 * math.sin(math.pi / 5))                               # from the middle of a ring to its corner
HIGH = math.sqrt(FAR**2 - WIDE**2)                                      # from iron to the middle of a ring
PLUS, MINUS = "#1D4ED8", "#C2410C"                                      # the two signs of a cloud
IRON = "#475569"
ORANGE, DEEP, PALE = "#E8872B", "#A8500F", "#F7C48C"                    # the colour of the solid, only in the drawings of the crystals


def five(o, r, start=0.0, step=1, n=5):
    """The corners of a ring on the page, the first one up and the next ones clockwise, turned by start degrees."""
    return [(o[0] + r * math.sin(math.radians(start + 360 * step * k / n)), o[1] + r * math.cos(math.radians(start + 360 * step * k / n))) for k in range(n)]


def sandwich(metal="Fe", turn=0.0, high=HIGH, hydrogens=True, sticks=True, lean=0.0, n=5, wide=WIDE):
    """Two rings over and under a metal along z. turn is the angle of the upper ring against the lower one, lean opens the rings like a book."""
    m = Mol().atom(metal, (0, 0, 0))
    for up, start in ((-1, 0.0), (1, turn)):
        a = math.radians(lean)
        way = (0.0, math.sin(a), up * math.cos(a))
        v = (0.0, up * math.cos(a), -math.sin(a)) if up > 0 else (0.0, math.cos(a), math.sin(a))
        first = len(m.atoms)
        for r, kind in ((wide, "C"), *(((wide + OUT, "H"),) if hydrogens else ())):
            for k in range(n):
                b = math.radians(start + 360 * k / n)
                p = tuple(high * w + r * (math.cos(b) * x + math.sin(b) * y) for w, x, y in zip(way, (1, 0, 0), v, strict=True))
                m.atom(kind, p, *([first + k] if kind == "H" else [0] if sticks else []))
        m.bonds += [(first + k, first + (k + 1) % n) for k in range(n)]
    return m


def tied_mol(bend=180.0):
    """The first drawing in space: each ring has one carbon atom with four bonds, tied to iron."""
    m = Mol().atom("Fe", (0, 0, 0))
    for s in (1, -1):
        a = math.radians((180 - bend) / 2)
        w = (0.0, s * math.cos(a), -math.sin(a))                        # from iron to the tied carbon atom
        z = (0.0, s * math.sin(a), math.cos(a))
        lean = math.radians(55)
        u = tuple(math.cos(lean) * p + math.sin(lean) * q for p, q in zip(w, z, strict=True))
        mid = tuple(2.05 * p + WIDE * q for p, q in zip(w, u, strict=True))
        first = len(m.atoms)
        for k in range(5):
            b = 2 * math.pi * k / 5
            d = tuple(-math.cos(b) * q + math.sin(b) * x for q, x in zip(u, (1, 0, 0), strict=True))
            m.atom("C", tuple(p + WIDE * q for p, q in zip(mid, d, strict=True)), *([0] if k == 0 else []))
        for k in range(5):
            c = m.atoms[first + k][1]
            d = unit(tuple(p - q for p, q in zip(c, mid, strict=True))) if k else tuple(math.cos(math.radians(75)) * p - math.sin(math.radians(75)) * q
                                                                                       for p, q in zip(w, z, strict=True))
            m.atom("H", tuple(p + OUT * q for p, q in zip(c, d, strict=True)), first + k)
        m.bonds += [(first + k, first + (k + 1) % 5) for k in range(5)]
    return m


def tied(c, o, s=0.8, letters=True, bend=0.0, hue=EDGE, hydrogens=True, width=1.6):
    """The first drawing on the page: iron at o and a ring on each side. bend turns both lines down by this angle. Gives the middles of the rings."""
    middles = []
    for side in (1, -1):
        a = math.radians(-bend)
        w = (side * math.cos(a), math.sin(a))
        near = (o[0] + 1.75 * s * w[0], o[1] + 1.75 * s * w[1])
        lean = math.radians(28)                                         # the ring leaves the line, so that hydrogen has room
        u = (w[0] * math.cos(lean) - side * w[1] * math.sin(lean), w[1] * math.cos(lean) + side * w[0] * math.sin(lean))
        mid = (near[0] + 0.85 * s * u[0], near[1] + 0.85 * s * u[1])
        base = math.atan2(-u[1], -u[0])
        pts = [(mid[0] + 0.85 * s * math.cos(base + side * 2 * math.pi * k / 5), mid[1] + 0.85 * s * math.sin(base + side * 2 * math.pi * k / 5)) for k in range(5)]
        c.segment((o[0] + 0.42 * s * w[0], o[1] + 0.42 * s * w[1]), near, color=hue, width=width)
        c.path(pts, color=hue, width=width, closed=True)
        for i, j in ((1, 2), (3, 4)):
            p, q = ((pts[i][0] + 0.16 * (mid[0] - pts[i][0]), pts[i][1] + 0.16 * (mid[1] - pts[i][1])),
                    (pts[j][0] + 0.16 * (mid[0] - pts[j][0]), pts[j][1] + 0.16 * (mid[1] - pts[j][1])))
            c.segment(p, q, color=hue, width=width)
        if hydrogens:
            for k in range(5):
                d = ((pts[k][0] - mid[0]) / (0.85 * s), (pts[k][1] - mid[1]) / (0.85 * s))
                if k == 0:                                              # the tied carbon atom: hydrogen goes down, away from the iron
                    t = math.radians(-side * 105)
                    d = (w[0] * math.cos(t) - w[1] * math.sin(t), w[0] * math.sin(t) + w[1] * math.cos(t))
                end = (pts[k][0] + 0.42 * s * d[0], pts[k][1] + 0.42 * s * d[1])
                c.segment(pts[k], end, color=hue, width=0.75 * width)
                spot = (pts[k][0] + 0.72 * s * d[0], pts[k][1] + 0.72 * s * d[1])
                c.label(spot, r"\mathrm{H" + ("_" + "abccb"[k] if letters else "") + "}", pos="center", gap=0, color=HYDROGEN)
        middles.append(mid)
    c.label(o, r"\mathrm{Fe}", pos="center", gap=0, color=IRON)
    return middles


def ring_above(c, o, r, start=0.0, filled=True, hue=EDGE, width=1.6, dot=0.09, fill=None, line="solid"):
    """A ring of five from above. filled: the corners are filled dots and the line is whole; else open dots and a thin line. Gives the corners."""
    pts = five(o, r, start)
    c.path(pts, color=hue, width=width, closed=True, fill=fill, dash=line)
    for p in pts:
        c.circle(p, dot, fill=hue if filled else "white", color=hue, width=1.1)
    return pts


def oval(o, a, b, first=0, last=360, n=48):
    return [(o[0] + a * math.cos(math.radians(first + (last - first) * k / n)), o[1] + b * math.sin(math.radians(first + (last - first) * k / n))) for k in range(n + 1)]


def dish(c, o, a=2.0, b=0.62, h=0.75, seed=7, count=26):
    """A closed dish of glass with orange crystals, seen a little from above. o is the middle of its floor."""
    rng = random.Random(seed)
    glass = "#64748B"
    c.path(oval(o, a, b), color=glass, width=1.0, fill="#F8FAFC", closed=True)
    spots = []
    while len(spots) < count:
        t, r = rng.uniform(0, 2 * math.pi), math.sqrt(rng.random())
        spots.append((o[0] + 0.74 * a * r * math.cos(t), o[1] + 0.06 + 0.66 * b * r * math.sin(t)))
    for x, y in sorted(spots, key=lambda p: -p[1]):
        crystal(c, (x, y), rng.uniform(0.15, 0.27), rng.uniform(0, 180))
    c.path(oval(o, a, b, 180, 360), color=glass, width=1.2)
    for s in (-1, 1):
        c.segment((o[0] + s * a, o[1]), (o[0] + s * a, o[1] + h), color=glass, width=1.2)
    top = (o[0], o[1] + h)
    c.path(oval(top, a + 0.1, b + 0.04), color=glass, width=1.3, closed=True)
    c.path(oval((top[0], top[1] - 0.24), a + 0.1, b + 0.04, 180, 360), color=glass, width=1.2)
    for s in (-1, 1):
        c.segment((o[0] + s * (a + 0.1), top[1]), (o[0] + s * (a + 0.1), top[1] - 0.24), color=glass, width=1.2)
    c.path(oval(top, 0.8 * a, 0.72 * b, 115, 165), color="#CBD5E1", width=1.4)


def crystal(c, o, s, angle):
    """One crystal: a leaning block with a light and a dark face."""
    a = math.radians(angle)
    turn = lambda p: (o[0] + s * (p[0] * math.cos(a) - p[1] * math.sin(a)), o[1] + 0.75 * s * (p[0] * math.sin(a) + p[1] * math.cos(a)))
    top = [turn(p) for p in ((-1.0, -0.35), (0.45, -0.6), (1.0, 0.35), (-0.45, 0.6))]
    low = [(x, y - 0.32 * s) for x, y in top]
    c.polygon(low, fill=DEEP, color=DEEP, width=0.6)
    for k in range(4):
        q = [top[k], top[(k + 1) % 4], low[(k + 1) % 4], low[k]]
        c.polygon(q, fill="#C9661A", color=DEEP, width=0.4)
    c.polygon(top, fill=ORANGE, color=DEEP, width=0.6)
    c.segment(top[3], turn((0.1, 0.0)), color=PALE, width=0.7)


def table(c, x, y, widths, rows, h=0.56, head=True, size="small", tone=None):
    """A table with its upper left corner at (x, y). The first cell of a row stands left, the others in the middle. Gives the height of the lower edge."""
    whole = sum(widths)
    for i, row in enumerate(rows):
        at = y - (i + 0.5) * h
        if head and i == 0:
            c.rounded_rect(x, at - h / 2, x + whole, at + h / 2, 0.05, color=None, fill=tint(SHORE, 0.72))
        elif tone and tone.get(i):
            c.rounded_rect(x, at - h / 2, x + whole, at + h / 2, 0.05, color=None, fill=tone[i])
        left = x
        for k, (w, words) in enumerate(zip(widths, row, strict=True)):
            if words:
                words = bold(words) if head and i == 0 else words
                say(c, left + 0.12 if k == 0 else left + w / 2, at, words, pos="right" if k == 0 else "center", size=size)
            left += w
        c.segment((x, at - h / 2), (x + whole, at - h / 2), color=SHORE, width=0.7)
    return y - len(rows) * h


def shade(sign, light=0.45):
    return {"fill": tint(PLUS if sign > 0 else MINUS, light), "color": PLUS if sign > 0 else MINUS, "width": 0.9}


def signed(c, o, name, s, turn=24.0, tilt=14.0):
    """An iron cloud with its two signs: plus in blue, minus in orange. s is the length of the longest lobe in centimetres."""
    put = lambda p: (o[0] + s * p[0], o[1] + s * p[1])
    parts = [(0.55 * seen(way, turn, tilt)[2], [put(p) for p in lobe(name, way, turn, tilt)], PART[name](*way)) for way in LOBES.get(name, ())]
    if name == "z2":
        for back in (0.0, math.pi):
            b = math.radians(turn) + back
            arc = [math.radians(t) for t in range(-90, 91, 6)]
            out, inn = ([put(seen((r * math.cos(b + t), r * math.sin(b + t), 0), turn, tilt)) for t in arc] for r in (0.46, 0.16))
            parts.append((-0.05 if back else 0.05, out + inn[::-1], -1))
    if name == "s":
        c.circle(o, 0.5 * s, **shade(1))
    for _, pts, sign in sorted(parts, key=lambda t: t[0]):
        c.polygon(pts, **shade(sign))
    c.circle(o, 0.05, fill="ink", color="ink", width=0.5)


def share(planes, k, n=5):
    """How much of the cloud of a ring sits at corner k. planes is 0, or 1 or 2 with s or c for the two of one height."""
    m, way = int(planes[0]), planes[1:]
    b = 2 * math.pi * m * k / n
    return math.sqrt(1 / n) if m == 0 else math.sqrt(2 / n) * (math.cos(b) if way == "c" else math.sin(b))


def ring_cloud(c, o, planes, r=0.9, s=0.75, flat=0.34, face=1):
    """A ring from the side with an upright cloud on each corner. face is 1 when the sign that share gives is on the upper side."""
    spots = [(o[0] + r * math.sin(2 * math.pi * k / 5 + 0.32), o[1] + flat * r * math.cos(2 * math.pi * k / 5 + 0.32), share(planes, k)) for k in range(5)]
    c.path([p[:2] for p in spots], color=EDGE, width=1.2, closed=True)
    for x, y, a in sorted(spots, key=lambda p: -p[1]):
        if abs(a) < 0.02:
            continue
        long = s * math.sqrt(abs(a))
        for up in (1, -1):
            pts = [(x + 0.26 * long * math.sin(t) * math.sin(t / 2), y + up * long * math.sin(t / 2) ** 2) for t in (2 * math.pi * j / 30 for j in range(31))]
            c.polygon(pts, **shade(up * face * a))


def check():
    assert abs(100 * WIDE - 122.5) < 0.1 and abs(100 * HIGH - 166.1) < 0.1
    for turn, lean in ((0, 0), (9, 0), (36, 0), (0, 12)):
        m = sandwich(turn=turn, lean=lean)
        far = [math.dist(m.atoms[0][1], p) for k, p in m.atoms if k == "C"]
        assert len(far) == 10 and all(abs(d - FAR) < 1e-9 for d in far)
        assert len(m.atoms) == 21 and len(m.bonds) == 30
    m = tied_mol()
    assert len(m.atoms) == 21 and len(m.bonds) == 22
    for p in ("0", "1c", "1s", "2c", "2s"):
        assert abs(sum(share(p, k) ** 2 for k in range(5)) - 1) < 1e-9
        for q in ("0", "1c", "1s", "2c", "2s"):
            assert p == q or abs(sum(share(p, k) * share(q, k) for k in range(5))) < 1e-9
    print("ferrocene of I3, Chapter 1: checked")


if __name__ == "__main__":
    check()
