"""Shared by the figures of S13, Chapter 4: the isotopes with their masses and shares, atoms as balls, bars of a mass spectrum, a
balance, and a road from the light isotope to the heavy one.

ISO has, for each isotope, the mass number, the mass in u and the share of the atoms in percent: the Live Chart of Nuclides of the
IAEA (refs/iaealivechart2026.yaml), read on 2026-12-23 as single values. WALL has the number that the wall table prints: the
standard atomic weights in refs/ciaaw2026.yaml, shortened as on a wall table. A number that the text gives is checked here or in the
program of its figure with an assert.
"""

import math

from chb.figlib import FILL, tint

from _s13_lines import Scale

LIGHT, HEAVY, MIDDLE, RARE, MEAN = "#0F6868", "#B45309", "#1D4ED8", "#6B7280", "#7E22CE"
U = 1.66053906892e-27                   # one u in kg, CODATA 2022
YEAR = 365.25 * 86400
ISO = {
    "H": ((1, 1.00783, 99.99),),
    "He": ((4, 4.00260, 99.9998),),
    "Li": ((6, 6.01512, 4.85), (7, 7.01600, 95.15)),
    "B": ((10, 10.01294, 19.65), (11, 11.00931, 80.35)),
    "Ne": ((20, 19.99244, 90.48), (21, 20.99385, 0.27), (22, 21.99139, 9.25)),
    "Mg": ((24, 23.98504, 78.965), (25, 24.98584, 10.011), (26, 25.98259, 11.025)),
    "Cl": ((35, 34.96885, 75.80), (37, 36.96590, 24.20)),
    "Cu": ((63, 62.92960, 69.15), (65, 64.92779, 30.85)),
    "Ga": ((69, 68.92557, 60.108), (71, 70.92470, 39.892)),
    "Br": ((79, 78.91834, 50.65), (81, 80.91629, 49.35)),
    "Au": ((197, 196.96657, 100.0),),
    "Pb": ((204, 203.97304, 1.4), (206, 205.97447, 24.1), (207, 206.97590, 22.1), (208, 207.97665, 52.4)),
}
WALL = {"H": "1.008", "He": "4.003", "Li": "6.94", "B": "10.81", "C": "12.011", "Ne": "20.180", "Mg": "24.305", "Cl": "35.45",
        "Cu": "63.546", "Ga": "69.723", "Br": "79.904", "Au": "196.97", "Pb": "207.2"}
PAIR = (LIGHT, HEAVY)
INK = {"Ne": (LIGHT, MIDDLE, HEAVY), "Mg": (LIGHT, MIDDLE, HEAVY), "Pb": (RARE, LIGHT, MIDDLE, HEAVY)}


def mean(symbol, whole=False, plain=False):
    """The mean mass of the atoms of an element: with the weights, or with whole numbers for the masses, or with no weights."""
    rows = ISO[symbol]
    if plain:
        return sum(m for _, m, _ in rows) / len(rows)
    return sum((a if whole else m) * s for a, m, s in rows) / sum(s for *_, s in rows)


assert [f"{mean(s):.2f}" for s in ("B", "Ne", "Mg", "Cl", "Cu", "Ga", "Br", "Pb")] == [
    "10.81", "20.18", "24.31", "35.45", "63.55", "69.72", "79.90", "207.22"]
assert f"{mean('Cl', plain=True):.2f}" == "35.97" and f"{mean('Cu', whole=True):.2f}" == "63.62"
assert f"{mean('Cl', whole=True):.2f}" == "35.48" and f"{mean('Li'):.3f}" == "6.967"
M_CL = (34.97, 36.97)
assert f"{76 * M_CL[0]:.1f}" == "2657.7" and f"{24 * M_CL[1]:.1f}" == "887.3" and f"{(76 * 34.97 + 24 * 36.97) / 100:.2f}" == "35.45"


def atom(c, x, y, r, colour, words="", size="footnotesize"):
    """An atom as a ball, with the mass number in it. The ball has no true size."""
    c.circle((x, y), r, color=colour, width=0.9, fill=tint(colour, 0.72))
    if words:
        c.label((x, y), str(words), pos="center", size=size, tick=True)


def places_of(n, k):
    """Which k of n places in a grid hold the rare kind: spread evenly, with no chance in it."""
    return set(sorted(range(n), key=lambda i: (i * 0.618034 + 0.31) % 1)[:k])


def field(c, x0, y0, cols, rows, step, r, heavy, colours=PAIR, frame=True):
    """A box with cols times rows atoms, and `heavy` of them of the second kind. (x0, y0) is the lower left corner."""
    if frame:
        c.rounded_rect(x0, y0, x0 + cols * step, y0 + rows * step, 0.08, color="muted", width=0.8)
    second = places_of(cols * rows, heavy)
    for i in range(cols * rows):
        x, y = x0 + (i % cols + 0.5) * step, y0 + (i // cols + 0.5) * step
        k = i in second
        c.circle((x, y), r * (1.0 if k else 0.86), color=colours[k], width=0.6, fill=tint(colours[k], 0.2 if k else 0.72))


def bars(c, symbol, box, lo, hi, ticks, full=100.0, shares=None, labels=True, w=0.34, name=True, fixed=1):
    """The mass spectrum of an element: one bar for each isotope at its mass, as high as its share in percent."""
    s = Scale(c, box, lo, hi)
    x0, y0, _, y1 = box
    for v in (25, 50, 75, 100):
        if v <= full:
            y = y0 + (y1 - y0) * v / full
            c.segment((x0, y), (box[2], y), color="light", width=0.5)
            c.label((x0, y), str(v), pos="left", size="footnotesize", gap=2, tick=True)
    colours = INK.get(symbol, PAIR)
    for k, (_, m, share) in enumerate(ISO[symbol]):
        v = share if shares is None else shares[k]
        s.bar(m, v, w=w, full=full, label=(f"{v:.{fixed}f}" if labels is True else labels[k] if labels else ""), fill=colours[k])
    s.axis(ticks, "mass" if name else "", "u" if name else "")
    c.segment((x0, y0), (x0, y1), color="ink", width=0.6)
    return s


def balance(c, x, y, left, right, tilt=0.0, arm=1.35, drop=1.05, height=1.9, pan=0.95):
    """A balance with its foot at (x, y). left and right are lists of (colour, words, radius): atoms on the pans. tilt in degrees
    is positive when the left pan is lower. Gives the middle points of the two pans."""
    top = (x, y + height)
    c.polygon([(x - 0.45, y), (x + 0.45, y), (x + 0.07, y + 0.2), (x - 0.07, y + 0.2)], color="ink", width=0.8, fill=tint("ink", 0.8))
    c.segment((x, y + 0.2), top, color="ink", width=1.8)
    dx, dy = arm * math.cos(math.radians(tilt)), arm * math.sin(math.radians(tilt))
    ends = ((x - dx, top[1] - dy), (x + dx, top[1] + dy))
    c.segment(*ends, color="ink", width=2.0)
    c.circle(top, 0.08, color="ink", width=0.7, fill="white")
    out = []
    for (u, v), things in zip(ends, (left, right), strict=True):
        p = v - drop
        half = pan / 2
        for s in (-1, 1):
            c.segment((u, v), (u + s * half, p), color="muted", width=0.6)
        c.segment((u - half, p), (u + half, p), color="ink", width=2.0)
        _heap(c, u, p + 0.03, things)
        out.append((u, p))
    return out


def _heap(c, x, y, things):
    """Atoms on a pan: up to three in the first row, the rest on them."""
    row, n = 0, len(things)
    first = 3 if n > 4 else 2 if n > 2 else n
    while things:
        now, things = things[:max(1, first - row)], things[max(1, first - row):]
        r = now[0][2]
        for k, (colour, words, q) in enumerate(now):
            atom(c, x + (k - (len(now) - 1) / 2) * 2.02 * r, y + r + row * 1.75 * r, q, colour, words, size="scriptsize" if q < 0.24 else "footnotesize")
        row += 1


def road(c, x0, x1, y, lo, hi, at, names, colours=PAIR):
    """A road from the light isotope at x0 to the heavy one at x1, with a flag at the mean. Gives the x of the flag."""
    c.path([(x0, y), (x1, y), (x1, y + 0.16), (x0, y + 0.16)], closed=True, color=None, fill=tint("ink", 0.85), layer=FILL)
    c.segment((x0, y), (x1, y), color="ink", width=0.8)
    f = x0 + (x1 - x0) * (at - lo) / (hi - lo)
    c.path([(x0, y), (f, y), (f, y + 0.16), (x0, y + 0.16)], closed=True, color=None, fill=tint(MEAN, 0.45), layer=FILL)
    for x, v, colour, name in ((x0, lo, colours[0], names[0]), (x1, hi, colours[1], names[1])):
        atom(c, x, y + 0.52, 0.3, colour, name)
        c.label((x, y), f"{v:.3f}", pos="below", size="footnotesize", gap=3, tick=True)
    c.segment((f, y), (f, y + 1.15), color=MEAN, width=1.4)
    c.polygon([(f, y + 1.15), (f + 0.42, y + 1.0), (f, y + 0.85)], color=MEAN, fill=MEAN, width=0.5)
    return f


__all__ = ["HEAVY", "INK", "ISO", "LIGHT", "M_CL", "MEAN", "MIDDLE", "PAIR", "RARE", "U", "WALL", "YEAR", "atom", "balance", "bars", "field",
           "mean", "places_of", "road"]
