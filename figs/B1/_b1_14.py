"""Shared by the figures of B1, Chapter 14: the map of the paths as a map of a metro, a frame for graphs, the sums of the chapter, and the small model
with a brake.

    metro(c)                                     # the map; numbers=True writes the carbon atoms into the stations
    at = Frame(c, (1.4, 1.2, 8, 5), (0, 10), (0, 2), range(0, 11, 2), (0, 1, 2), "time", "P")
    run(4, 0.5)                                  # the product against time with a brake of h = 4, when the use goes to 0.5
"""

import math

import numpy as np
from _b1 import LIPID, PROTEIN, STRUT, page, tint
from chb.figlib.tikz import BACK

SUGAR, FAT, AMINO, RING, OUT = "#9A3412", LIPID, PROTEIN, "#374151", "#6B7280"
GREY, HOT, PALE = "#6B7280", "#BE123C", "#CBD5E1"
WET = "#DCEBF7"
CM = 2.54 / 72.27

# ------------------------------------------------------------------------------------------------ the sums of the chapter
WARM, COLD = 8.314e-3 * 310.15, 8.314e-3 * 298.15          # RT in kJ/mol at 37 and 25 °C
ATP = -30.5                                                # kJ/mol, the standard value of the whole book


def pays(ratio, phosphate=0.020, rt=WARM):
    """Delta G of ATP and water in kJ/mol, for a ratio of ATP to ADP and the phosphate in mol/L."""
    return ATP + rt * math.log(phosphate / ratio)


assert [round(pays(r), 1) for r in (1, 10, 100, 1000)] == [-40.6, -46.5, -52.5, -58.4]
assert round(pays(9.6 / 0.55), 1) == -48.0


def rest(h, k):
    """The level at which 2/(1 + P^h) = kP; h = 0 is the line without a brake."""
    if h == 0:
        return 1 / k
    lo, hi = 0.0, 5.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 2 / (1 + m ** h) > k * m else (lo, m)
    return (lo + hi) / 2


assert [round(rest(h, 0.5), 2) for h in (0, 1, 2, 4)] == [2.0, 1.56, 1.38, 1.23] and round(rest(4, 2), 3) == 0.755


def run(h, k, change=2.0, end=12.0, d=0.01):
    """The points (time, P) of the model. The use goes from 1 to k at the time change."""
    p, out = 1.0, [(0.0, 1.0)]

    def slope(q, use):
        return (2 / (1 + q ** h) if h else 1.0) - use * q

    n = round(end / d)
    for i in range(n):
        use = k if (i + 0.5) * d > change else 1.0
        a = slope(p, use)
        b = slope(p + d / 2 * a, use)
        e = slope(p + d / 2 * b, use)
        f = slope(p + d * e, use)
        p += d / 6 * (a + 2 * b + 2 * e + f)
        out.append(((i + 1) * d, p))
    return out


# ------------------------------------------------------------------------------------------------ words, boxes, graphs
def say(c, x, y, words, colour="ink", pos="center", gap=0):
    c.text((x, y), STRUT + words, color=colour, pos=pos, gap=gap)


def rows(c, x, y, lines, colour="ink", pos="center", step=0.42):
    for k, t in enumerate(lines):
        say(c, x, y + step * ((len(lines) - 1) / 2 - k), t, colour, pos)


def bar(c, x, y, w, h, colour="ink", fill=None, width=0.8, **kw):
    """A rectangle with its lower left corner at (x, y); a negative h goes down."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=fill, color=colour, width=width, **kw)


def minus(t):
    return ("$-$" if t < 0 else "") + f"{abs(t):g}"


class Frame:
    """A frame with two scales. f(x, y) gives the place on the page."""

    def __init__(self, c, box, xs, ys, xticks, yticks, across="", up="", plus=False):
        self.box, self.xs, self.ys = box, xs, ys
        x0, y0, x1, y1 = box
        for t in yticks:
            q = self(xs[0], t)
            c.segment(q, (x1, q[1]), color="light", width=0.5, layer=BACK)
            c.text((x0 - 0.12, q[1]), ("$+$" if plus and t > 0 else "") + minus(t), pos="left", gap=0)
        for t in xticks:
            q = self(t, ys[0])
            c.segment(q, q - (0, 0.09), color="ink", width=0.7)
            c.text((q[0], y0 - 0.3), minus(t), gap=0)
        c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.9)
        if across:
            c.text(((x0 + x1) / 2, y0 - 0.78), STRUT + across, gap=0)
        if up:
            c.text((x0, y1 + 0.32), STRUT + up, pos="right", gap=0)

    def __call__(self, x, y):
        x0, y0, x1, y1 = self.box
        return np.array([x0 + (x - self.xs[0]) / (self.xs[1] - self.xs[0]) * (x1 - x0), y0 + (y - self.ys[0]) / (self.ys[1] - self.ys[0]) * (y1 - y0)])

    def curve(self, c, xs, f, colour, width=1.8, dash="solid"):
        c.path([self(x, f(x)) for x in xs], color=colour, width=width, dash=dash)

    def path(self, c, pts, colour, width=1.8, dash="solid"):
        c.path([self(*p) for p in pts], color=colour, width=width, dash=dash)


def hexagon(c, x, y, r=0.4, colour=SUGAR):
    """A sugar as a ring of six."""
    c.polygon([(x + r * math.cos(math.radians(60 * j)), y + r * math.sin(math.radians(60 * j))) for j in range(6)], fill=tint(colour, 0.8), color=colour, width=1.4)


def coin(c, x, y, n=3, base=True, left=False, r=0.25):
    """ATP (n = 3), ADP (n = 2) or a phosphate group (n = 1, base=False): the base with its sugar as a square, and n discs. left puts the groups to the left."""
    s = -1 if left else 1
    if base:
        c.rounded_rect(x - 0.3, y - 0.3, x + 0.3, y + 0.3, 0.08, fill=tint("#1E3A8A", 0.8), color="#1E3A8A", width=1.2)
        say(c, x, y, "A")
    for k in range(n):
        u = x + s * (0.3 + r + 2 * r * k) if base else x + 2 * r * k
        c.circle((u, y), r, fill="#FDE68A", color="#92400E", width=1.2)
        say(c, u, y, "P")


# ------------------------------------------------------------------------------------------------ the map
MID, R = (7.9, 2.55), 1.55
STATIONS = {                       # name: (x, y, the words, where they stand, the number of carbon atoms)
    "glucose": (1.3, 7.7, ["glucose"], "above", "6"),
    "sugar-p": (4.4, 7.7, ["glucose phosphate"], "above", "6"),
    "three-p": (7.9, 7.7, ["three-carbon phosphate"], "above", "3"),
    "pyruvate": (11.4, 7.7, ["pyruvate"], "above", "3"),
    "acetyl": (7.9, 5.35, ["acetyl-CoA"], "upleft", "2"),
    "fat": (1.3, 5.35, ["fat"], "above", "51"),
    "acids": (4.4, 5.35, ["long acids"], "above", "16"),
    "amino": (12.55, 3.7, ["amino", "acids"], "over", ""),
}


def _on(deg, r=R):
    return MID[0] + r * math.cos(math.radians(deg)), MID[1] + r * math.sin(math.radians(deg))


for _n, _a, _w, _p, _k in (("oxalo", 145, ["oxaloacetate"], "left", "4"), ("citrate", 35, ["citrate"], "right", "6"),
                           ("keto", -35, ["ketoglutarate"], "lowright", "5"), ("succ", -145, ["succinate"], "left", "4")):
    STATIONS[_n] = (*_on(_a), _w, _p, _k)
assert len(STATIONS) == 12
COLOUR = {"glucose": SUGAR, "sugar-p": SUGAR, "three-p": SUGAR, "pyruvate": SUGAR, "fat": FAT, "acids": FAT, "amino": AMINO,
          "acetyl": RING, "oxalo": RING, "citrate": RING, "keto": RING, "succ": RING}
LINES = {"sugar": SUGAR, "fat": FAT, "amino": AMINO, "ring": RING}


def _head(c, p, q, colour, size=0.24):
    """A filled arrow head with its tip at q, in the direction from p to q."""
    d = np.subtract(q, p) / math.hypot(q[0] - p[0], q[1] - p[1])
    n = np.array((-d[1], d[0]))
    q = np.array(q)
    c.polygon([q, q - size * 1.25 * d + size * 0.62 * n, q - size * 1.25 * d - size * 0.62 * n], fill=colour, color=None)


def co2(c, p, q, colour=OUT, words="CO$_2$", pos="right", hot=False):
    """A door: a dashed way from the line to CO2."""
    c.segment(p, q, color=HOT if hot else colour, width=1.5, dash="dashed")
    _head(c, p, np.add(q, 0.12 * np.subtract(q, p) / math.hypot(q[0] - p[0], q[1] - p[1])), HOT if hot else colour, 0.2)
    c.text(np.add(q, 0.15 * np.subtract(q, p) / math.hypot(q[0] - p[0], q[1] - p[1])), STRUT + words, pos=pos, gap=2, color=HOT if hot else "ink")


def station(c, name, colour, numbers=False, words=True, r=None):
    x, y, lines, pos, n = STATIONS[name]
    r = r or (0.3 if numbers else 0.2)
    c.circle((x, y), r, fill="white", color=colour, width=2.2)
    if numbers and n:
        c.text((x, y), STRUT + n, gap=0)
    if not words:
        return
    g = r + 0.1
    if pos == "above":
        rows(c, x, y + g + 0.2, lines)
    elif pos == "over":
        lines = [*lines, "2 to 5 C"] if numbers else lines
        rows(c, x, y + g + 0.2 + 0.21 * (len(lines) - 1), lines)
    elif pos == "left":
        rows(c, x - g, y, lines, pos="left")
    elif pos == "right":
        rows(c, x + g, y + 0.05, lines, pos="right")
    elif pos == "lowright":
        rows(c, x + g - 0.1, y - 0.3, lines, pos="right")
    elif pos == "upleft":
        rows(c, x - g + 0.1, y + 0.5, lines, pos="left")


def metro(c, colours=None, numbers=False, doors=True, words=True, hot=False):
    """The map: three lines, one ring, twelve stations, three doors. colours changes the colour of a line, for example {"sugar": PALE}."""
    k = dict(LINES, **(colours or {}))
    w = 4.2
    s = {n: v[:2] for n, v in STATIONS.items()}

    def way(pts, colour, tip=0.36):
        """A thick line; its head ends just before the station at the end."""
        a, b = np.array(pts[-2], float), np.array(pts[-1], float)
        d = (b - a) / np.linalg.norm(b - a)
        end = b - tip * d
        c.path([*pts[:-1], tuple(end - 0.2 * d)], color=colour, width=w)
        _head(c, a, end, colour, 0.3)

    ax, ay = s["acetyl"]
    way([s["glucose"], s["sugar-p"]], k["sugar"])
    way([s["sugar-p"], s["three-p"]], k["sugar"])
    way([s["three-p"], s["pyruvate"]], k["sugar"])
    px, py = s["pyruvate"]
    way([(px, py), (px - 1.1, py - 1.1), (ax + py - 1.1 - ay, py - 1.1), (ax, ay)], k["sugar"])
    way([s["fat"], s["acids"]], k["fat"])
    way([s["acids"], (ax, ay)], k["fat"])
    # the amino acids: up to pyruvate, across to the acetyl group, and down to the ring
    mx, my = s["amino"]
    way([(mx, my), (px + 0.5, my), (px, my + 0.5), (px, py)], k["amino"])
    way([(px, ay - 0.5), (px - 0.5, ay), (ax, ay)], k["amino"])
    kx, ky = s["keto"]
    way([(mx, my), (mx, ky + 0.5), (mx - 0.5, ky), (kx, ky)], k["amino"])
    # the ring, with the way
    c.path([_on(t) for t in range(0, 361, 4)], color=k["ring"], width=w)
    for t in (62, 12, -62, 184):
        _head(c, _on(t + 6), _on(t - 5), k["ring"], 0.3)
    way([(ax, ay), _on(90, R + 0.05)], k["ring"], 0.0)
    if doors:
        co2(c, (9.75, py - 1.1), (9.75, py - 1.68), pos="right", hot=hot)
        co2(c, _on(-12), (10.35, _on(-12)[1] - 0.05), hot=hot)
        co2(c, _on(-90), (MID[0], 0.45), hot=hot)
    pale = {"glucose": "sugar", "sugar-p": "sugar", "three-p": "sugar", "pyruvate": "sugar", "fat": "fat", "acids": "fat", "amino": "amino"}
    for n in STATIONS:
        station(c, n, k[pale.get(n, "ring")], numbers, words)


__all__ = ["AMINO", "ATP", "CM", "COLD", "COLOUR", "FAT", "Frame", "GREY", "HOT", "MID", "OUT", "PALE", "R", "RING", "STATIONS", "SUGAR", "WARM", "WET",
           "bar", "co2", "coin", "hexagon", "metro", "minus", "page", "pays", "rest", "rows", "run", "say", "station", "tint"]
