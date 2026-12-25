"""The map of metabolism of B2: one layout for the whole volume (Section 1 of docs/plan/volumes/B2.md). Nobody moves a station.

    page(c, FULL, 3.5)
    m = Map(c, lit=("glycolysis",), seen=("fermentation",), here="pyruvate")
    m.mark("glycolysis", "atp", at=0.3)          # a small ATP beside the first street of the path
    m.word("pyruvate", "3 carbon atoms")         # words at a station

The colour of a street says what moves in it, with the colours of the books: carbon is black, electrons are blue, protons are
orange. Nitrogen has a colour of its own. A street in `lit` is wide and in its colour, one in `seen` (an earlier chapter) is
thin and dark, and every other one is pale. `here` puts the mark of the reader at a station. A street belongs to the chapter that explains it. A new street or station changes this file
and the plan in the same pull request. The map is a sketch: one arrow stands for many steps, and the text says so.
"""

import math

from _b2 import CARBON, ELECTRON, GIBBS, GREY, PROTON, STRUT, WRONG, adp, atp, proton, tint, tray

WIDTH, HEIGHT = 5.35, 3.5                # inches: the size that the map needs
NITROGEN, LEAF = "#0E7490", "#4D7C0F"  # no colour of a book: nitrogen, and the frame of the leaf
DARK, PALE = "#6B7280", "#CDD2D8"        # a street that was seen, and one that comes later

# the station: the middle in cm, the words, and whether it is an entrance
STATIONS = {
    "protein": (1.65, 8.28, "protein"), "sugar": (7.1, 8.28, "sugar, starch"), "fat": (11.6, 8.28, "fat"),
    "amino": (1.65, 7.1, "amino acids"), "urea": (1.65, 5.85, "urea"),
    "store": (4.1, 7.35, "glycogen"), "hexose": (7.1, 7.35, "glucose 6-phosphate"), "triose": (7.1, 6.35, "two trioses"),
    "fatty": (11.6, 7.1, "fatty acids"), "ketone": (11.6, 5.85, "ketone bodies"),
    "pyruvate": (7.1, 5.2, "pyruvate"), "ends": (4.45, 5.2, "lactate, alcohol"),
    "acetyl": (7.1, 3.9, "acetyl group"), "circle": (7.1, 2.05, "citric|acid|cycle"),
    "chain": (9.85, 2.95, "respiratory chain"), "gradient": (9.85, 1.75, "more H⁺ outside"), "synthase": (9.85, 0.75, "ATP synthase"),
    "oxygen": (12.72, 3.85, "O₂"), "water": (12.72, 2.85, "water"), "co2": (4.15, 1.6, "CO₂"), "atp": (12.72, 0.75, "ATP"),
    "light": (1.65, 3.75, "light, water"), "calvin": (1.65, 1.6, "Calvin cycle"),
}
RING = 0.85                              # radius of the round place

# the street: the stations in order, the chapter, the colour. A pair of numbers between two stations is a corner of the way
STREETS = {
    "food": ((("protein", "amino"), ("sugar", "hexose"), ("fat", "fatty")), 1, CARBON),
    "glycolysis": ((("hexose", "triose"), ("triose", "pyruvate")), 5, CARBON),
    "fermentation": ((("pyruvate", "ends"),), 6, CARBON),
    "to-acetyl": ((("pyruvate", "acetyl"), ("pyruvate", "co2")), 7, CARBON),
    "circle": ((("acetyl", "circle"), ("circle", "co2")), 7, CARBON),
    "fats": ((("fatty", "acetyl"),), 8, CARBON),
    "ketones": ((("acetyl", "ketone"),), 8, CARBON),
    "nitrogen": ((("amino", "urea"),), 9, NITROGEN),
    "amino-carbon": ((("amino", "acetyl"), ("amino", "pyruvate")), 9, CARBON),
    "trays": ((("circle", "chain"),), 10, ELECTRON),
    "electrons": ((("chain", "water"), ("oxygen", "chain")), 10, ELECTRON),
    "protons": ((("chain", "gradient"),), 10, PROTON),
    "synthase": ((("gradient", "synthase"), ("synthase", "atp")), 11, PROTON),
    "light": ((("light", "calvin"),), 12, ELECTRON),
    "calvin": ((("calvin", "sugar"), ("co2", "calvin")), 12, CARBON),
    "store": ((("hexose", "store"), ("store", "hexose")), 13, CARBON),
    "back": ((("pyruvate", "hexose"), ("hexose", "sugar")), 13, CARBON),
}


def _box(name):
    x, y, words = STATIONS[name]
    if name == "circle":
        return x, y, 2 * RING, 2 * RING
    return x, y, max(1.0, 0.148 * len(words) + 0.36), 0.52


def _edge(name, q):
    """The point where the way from the middle of a station to q leaves the station."""
    x, y, w, h = _box(name)
    dx, dy = q[0] - x, q[1] - y
    if name == "circle":
        d = math.hypot(dx, dy)
        return x + RING * dx / d, y + RING * dy / d
    t = min(w / 2 / abs(dx) if dx else 9e9, h / 2 / abs(dy) if dy else 9e9)
    return x + t * dx, y + t * dy


def way(a, b, corners=(), gap=0.06):
    """The points of the way from the station a to the station b."""
    pa, pb = _box(a)[:2], _box(b)[:2]
    if {a, b} == {"pyruvate", "hexose"}:                          # the way back runs beside the way down
        x = 8.3
        return [(_box(a)[0] + _box(a)[2] / 2 + gap, pa[1]), (x, pa[1]), (x, pb[1] - 0.26 - gap)]
    if (a, b) == ("calvin", "sugar"):                             # from the leaf up to the sugar, left of the protein
        return [(_box(a)[0] - _box(a)[2] / 2, 1.6), (0.3, 1.6), (0.3, 8.83), (7.1, 8.83), (7.1, 8.28 + 0.26 + gap)]
    if {a, b} == {"hexose", "store"}:                             # in above, out below
        s = 0.11 if a == "hexose" else -0.11
        ends = (_box("hexose")[0] - _box("hexose")[2] / 2 - gap, _box("store")[0] + _box("store")[2] / 2 + gap)
        return [(x, pa[1] + s) for x in (ends if a == "hexose" else ends[::-1])]
    if (a, b) == ("hexose", "sugar"):                             # sugar for the blood, right of the way in
        return [(7.75, pa[1] + 0.26 + gap), (7.75, pb[1] - 0.26 - gap)]
    if (a, b) == ("pyruvate", "co2"):                             # the carbon that leaves on the way to the acetyl group
        return [(7.1, 4.46), (pb[0], 4.46), (pb[0], pb[1] + 0.26 + gap)]
    if (a, b) == ("circle", "co2"):
        return [(pa[0] - math.sqrt(RING**2 - 0.45**2) - gap, 1.6), (pb[0] + _box(b)[2] / 2 + gap, 1.6)]
    if (a, b) == ("amino", "pyruvate"):
        return [(2.9, 5.85), (6.6, 5.85), (6.6, pb[1] + 0.26 + 0.03)]
    if (a, b) == ("oxygen", "chain"):
        return [(12.2, 3.8), (11.8, 3.8), (11.8, 3.08), (_box(b)[0] + _box(b)[2] / 2 + gap, 3.08)]
    if (a, b) == ("chain", "water"):
        return [(_box(a)[0] + _box(a)[2] / 2 + gap, 2.85), (_box(b)[0] - _box(b)[2] / 2 - gap, 2.85)]
    if (a, b) == ("circle", "chain"):
        return [_edge(a, pb), (_box(b)[0] - _box(b)[2] / 2 - gap, pb[1])]
    if (a, b) == ("acetyl", "ketone"):
        return [(_box(a)[0] + _box(a)[2] / 2, 3.75), (11.65, 3.75), (11.65, 5.85 - 0.26 - gap)]
    if (a, b) == ("fatty", "acetyl"):
        return [(_box(a)[0] - _box(a)[2] / 2, 7.1), (9.9, 7.1), (9.9, 4.05), (_box(b)[0] + _box(b)[2] / 2 + gap, 4.05)]
    if (a, b) == ("amino", "acetyl"):
        return [(_box(a)[0] + _box(a)[2] / 2, 7.1), (2.9, 7.1), (2.9, 3.9), (_box(b)[0] - _box(b)[2] / 2 - gap, 3.9)]
    p, q = _edge(a, corners[0] if corners else pb), _edge(b, corners[-1] if corners else pa)
    pts = [p, *corners, q]
    for k, n in ((0, 1), (-1, -2)):
        d = math.dist(pts[k], pts[n])
        pts[k] = (pts[k][0] + gap * (pts[n][0] - pts[k][0]) / d, pts[k][1] + gap * (pts[n][1] - pts[k][1]) / d)
    return pts


class Map:
    def __init__(self, c, lit=(), seen=(), here=None, frames=True, entrances=False):
        """lit and seen are names of STREETS or numbers of chapters. entrances puts the three doors in strong colour."""
        self.c = c
        lit, seen = self._streets(lit), self._streets(seen)
        self.lit = lit
        on, dark = set(), set()
        if frames:
            c.rounded_rect(5.45, 0.3, 11.4, 4.75, 0.3, color="#B45309", width=1.0, fill=tint("#B45309", 0.95))
            c.text((5.55, 0.62), STRUT + "mitochondrion", pos="right", color="#B45309", gap=0)
            c.rounded_rect(0.52, 1.1, 2.8, 4.75, 0.3, color=LEAF, width=1.0, fill=tint(LEAF, 0.95))
            c.text((1.65, 4.4), STRUT + "leaf", color=LEAF, gap=0)
        order = sorted(STREETS, key=lambda s: (s in lit, s in seen))
        for s in order:
            parts, _, ink = STREETS[s]
            colour, width = (ink, 1.9) if s in lit else (DARK, 1.1) if s in seen else (PALE, 0.9)
            for p in parts:
                a, b, corners = p[0], p[-1], p[1:-1]
                pts = way(a, b, corners)
                if len(pts) > 2:
                    c.path(pts[:-1], color=colour, width=width)
                c.arrow(pts[-2], pts[-1], color=colour, width=width)
                (on if s in lit else dark if s in seen else set()).update({a, b})
        for name, (x, y, words) in STATIONS.items():
            door = entrances and name in ("protein", "sugar", "fat")
            ink = "ink" if name in on or name in dark or door else "#9AA1AB"
            edge = CARBON if name in on or door else "#6B7280" if name in dark else "#C5CAD1"
            fill = "#FFF7E0" if door else "white"
            if name == "circle":
                c.circle((x, y), RING, color=edge, fill=fill, width=2.0 if name in on else 1.0)
                for k, w in enumerate(words.split("|")):
                    c.text((x, y + 0.4 * (1 - k)), STRUT + w, color=ink, gap=0)
                continue
            _, _, w, h = _box(name)
            c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=edge, fill=fill, width=1.5 if name in on or door else 0.8)
            c.text((x, y), STRUT + words, color=ink, gap=0)
        if here:
            x, y, w, h = _box(here)
            self.reader(x + w / 2 - 0.02, y + h / 2 - 0.02)

    @staticmethod
    def _streets(names):
        out = set()
        for n in names:
            if isinstance(n, int):
                out |= {s for s, v in STREETS.items() if v[1] == n}
            elif n in STREETS:
                out.add(n)
            else:
                raise ValueError(f"{n} is no street: {', '.join(STREETS)}")
        return out

    def reader(self, x, y, r=0.14):
        """The place of the reader: a red pin with its point at (x, y), leaning to the right."""
        u, k = math.sqrt(0.5), 2.0 * r
        q = [(x + u * (a - b), y + u * (a + b)) for a, b in ((0, 0), (0.8 * k, 0.8 * r), (0.8 * k, -0.8 * r))]
        self.c.polygon(q, fill=WRONG, color=WRONG, width=0.8)
        self.c.circle((x + u * k, y + u * k), r, fill="white", color=WRONG, width=1.8)

    def spot(self, street, part=0, at=0.5, off=0.0):
        """The point at the share `at` of a part of a street, moved to the left of its way by off."""
        p = STREETS[street][0][part]
        pts = way(p[0], p[-1], p[1:-1])
        legs = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
        go = at * sum(legs)
        for (a, b), d in zip(zip(pts, pts[1:]), legs):
            if go <= d + 1e-9:
                u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
                return a[0] + go * u[0] - off * u[1], a[1] + go * u[1] + off * u[0]
            go -= d
        return pts[-1]

    def mark(self, street, what, part=0, at=0.5, off=0.32):
        """A small sign beside a street: atp, adp, nadh, nad, qh2, proton or gate."""
        x, y = self.spot(street, part, at, off)
        if what in ("atp", "adp"):
            {"atp": atp, "adp": adp}[what](self.c, x, y, 0.2, "")
        elif what in ("nadh", "nad", "qh2"):
            tray(self.c, x, y, what != "nad", what == "qh2", 0.17, "")
        elif what == "proton":
            proton(self.c, x, y, 0.14)
        elif what == "gate":
            self.c.segment((x - 0.12, y - 0.16), (x - 0.12, y + 0.16), color=GIBBS, width=2.0)
            self.c.segment((x + 0.12, y - 0.16), (x + 0.12, y + 0.16), color=GIBBS, width=2.0)
        else:
            raise ValueError(f"{what} is no mark of the map")

    def word(self, station, words, pos="below", color="mutedtext"):
        """Words beside a station."""
        x, y, w, h = _box(station)
        at = {"below": (x, y - h / 2), "above": (x, y + h / 2), "left": (x - w / 2, y), "right": (x + w / 2, y)}[pos]
        self.c.text(at, STRUT + words, pos=pos, color=color, gap=3)


__all__ = ["HEIGHT", "STATIONS", "STREETS", "WIDTH", "Map", "way"]
