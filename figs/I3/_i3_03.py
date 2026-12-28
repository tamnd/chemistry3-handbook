"""I3, Chapter 3: the numbers of the bands, one ruler for all spectra, and carbon monoxide drawn flat.

    r = Ruler(c, 1.0, 12.4, 2250, 1700, 1.2)      # high numbers left, as in the papers
    r.axis((2200, 2000, 1800))
    r.hills([(1934, 1), (1835, 2)], 1.4, hue=GIFT) # each band as (place, height)
    co(c, (3.0, 2.0), 0)                           # a carbon atom at the place, oxygen to the right

The numbers come from data/I3/carbonyl-bands and data/I3/f7-band-counts. Run the file to check the computed ones.
"""

import csv
import math
import os

from _i3 import CARBON, DISC, EDGE, GIFT, OXYGEN, SHORE, say

from chb.figlib import tint

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def rows(folder, name):
    with open(os.path.join(ROOT, "data", "I3", folder, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


BANDS = {r["substance"]: r for r in rows("carbonyl-bands", "bands.csv")}
BAND = {k: float(r["band_per_cm"]) for k, r in BANDS.items()}
SHARE = {k: float(r["share_of_free_co"]) for k, r in BANDS.items()}
HEAVY = {k: float(r["band_with_carbon_13"]) for k, r in BANDS.items()}
THREE = rows("carbonyl-bands", "three-co.csv")
FIVE = (("[Ti(CO)6]^2-", "[Ti(CO)6]2-", -2), ("[V(CO)6]^-", "[V(CO)6]-", -1), ("Cr(CO)6", "Cr(CO)6", 0), ("[Mn(CO)6]^+", "[Mn(CO)6]+", 1),
        ("[Fe(CO)6]^2+", "[Fe(CO)6]2+", 2))
CLOUD, CLOUDY = "#1D4ED8", "#DBEAFE"                                    # the two tones of the signs
METALLIC, METALLY = "#475569", "#E2E8F0"

# the shapes computed with springs and arrows: (place, strength)
FAC, MER = [(1934, 1.0), (1835, 2.0)], [(1972, 0.16), (1848, 0.84), (1820, 2.0)]
CIS = [(1995, 0.32), (1856, 0.68), (1835, 1.0), (1820, 2.0)]


def line_of_five():
    x = [q for _, _, q in FIVE]
    y = [BAND[k] for _, k, _ in FIVE]
    slope = sum(a * b for a, b in zip(x, y, strict=True)) / sum(a * a for a in x)
    return sum(y) / 5, slope


def hill(x, places, half):
    """The height of a sum of bands at x. half is half the width at half the height."""
    return sum(h / (1 + ((x - p) / half) ** 2) for p, h in places)


class Ruler:
    """A ruler of wavenumbers from x0 (the high number) to x1 (the low one) at the height y."""

    def __init__(self, c, x0, x1, high, low, y):
        self.c, self.x0, self.x1, self.high, self.low, self.y = c, x0, x1, high, low, y

    def at(self, band):
        return self.x0 + (self.high - band) / (self.high - self.low) * (self.x1 - self.x0)

    def axis(self, ticks, words="wavenumber in cm⁻¹", y=None, numbers=True, size="small"):
        c, y = self.c, self.y if y is None else y
        c.segment((self.x0, y), (self.x1, y), color="ink", width=0.9)
        for t in ticks:
            c.segment((self.at(t), y), (self.at(t), y - 0.1), color="ink", width=0.9)
            if numbers:
                say(c, self.at(t), y - 0.32, f"${t}$", size=size)
        if words:
            say(c, (self.x0 + self.x1) / 2, y - 0.76, words, size=size)

    def hills(self, places, height, y=None, half=7.0, hue=GIFT, top=None, fill=0.86, width=1.4, dash="solid"):
        """The bands as hills. top is the strength that gets the whole height; without it, it is the highest point."""
        c, y = self.c, self.y if y is None else y
        n = 420
        xs = [self.high + (self.low - self.high) * k / n for k in range(n + 1)]
        ys = [hill(x, places, half) for x in xs]
        top = top or max(ys)
        pts = [(self.at(x), y + height * v / top) for x, v in zip(xs, ys, strict=True)]
        if fill:
            c.polygon([(self.x0, y), *pts, (self.x1, y)], fill=tint(hue, fill), color=None)
        c.path(pts, color=hue, width=width, dash=dash)
        return lambda x: y + height * hill(x, places, half) / top


def ball(c, p, r, hue, sign="", light=0.62, size="small"):
    c.circle(p, r, fill=tint(hue, light), color=hue, width=1.1)
    if sign:
        c.label(p, rf"\mathrm{{{sign}}}", pos="center", gap=0, size=size)


def metal(c, p, r=0.36, sign="M", size="small"):
    c.circle(p, r, fill=DISC, color=EDGE, width=1.1)
    if sign:
        c.label(p, rf"\mathrm{{{sign}}}", pos="center", gap=0, size=size)


def bonds(c, p, q, n=1, gap=0.09, hue="#7B8797", width=1.6, dash="solid"):
    """n lines from p to q."""
    d = math.dist(p, q)
    u = (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
    for k in range(n):
        s = gap * (k - (n - 1) / 2)
        c.segment((p[0] + s * u[0], p[1] + s * u[1]), (q[0] + s * u[0], q[1] + s * u[1]), color=hue, width=width, dash=dash)


def co(c, p, angle=0, far=0.72, r=0.2, signs=True, lines=3, size="scriptsize"):
    """Carbon at p and oxygen at the distance far in the direction angle. Gives the place of oxygen."""
    a = math.radians(angle)
    q = (p[0] + far * math.cos(a), p[1] + far * math.sin(a))
    bonds(c, p, q, lines, gap=0.07, width=1.2)
    ball(c, p, r, CARBON, "C" if signs else "", size=size)
    ball(c, q, r * 1.08, OXYGEN, "O" if signs else "", size=size)
    return q


def lobe(c, p, angle, long, wide, fill, hue, width=1.1, n=40):
    """A drop from p in the direction angle."""
    a = math.radians(angle)
    pts = []
    for k in range(n + 1):
        t = math.pi * k / n
        u = long * (1 - math.cos(t)) / 2
        pts.append((u, wide / 2 * math.sin(t) * (0.55 + 0.45 * u / long)))
    whole = pts + [(u, -v) for u, v in reversed(pts)]
    c.polygon([(p[0] + u * math.cos(a) - v * math.sin(a), p[1] + u * math.sin(a) + v * math.cos(a)) for u, v in whole], fill=fill, color=hue,
              width=width)


def sign(c, p, plus, hue="ink", r=0.09, width=1.4):
    c.segment((p[0] - r, p[1]), (p[0] + r, p[1]), color=hue, width=width)
    if plus:
        c.segment((p[0], p[1] - r), (p[0], p[1] + r), color=hue, width=width)


def pi_star(c, p, q, turned=False, hue=CLOUD, big=0.62, small=0.42, long=0.95, signs=True, dark=None, pale=None):
    """The empty cloud with the star over C at p and O at q, on a level line. Large at carbon, and the sign changes on the way to oxygen."""
    dark, pale = dark or tint(hue, 0.45), pale or tint(hue, 0.88)
    for (x, y), way, w, h, plus in ((p, 105, big, long, True), (p, -105, big, long, False), (q, 75, small, long * 0.72, False),
                                    (q, -75, small, long * 0.72, True)):
        up = plus != turned
        lobe(c, (x, y), way, h, w, dark if up else pale, hue)
        if signs:
            a = math.radians(way)
            sign(c, (x + 0.6 * h * math.cos(a), y + 0.6 * h * math.sin(a)), up, "ink", r=0.07, width=1.1)


def d_between(c, p, hue=METALLIC, long=1.0, wide=0.62, turned=False, dark=None, pale=None, signs=True, ways=(45, 135, 225, 315), at=0.62):
    """A d cloud that stands between the neighbours: four lobes with the signs in turn. The upper right one is plus."""
    dark, pale = dark or tint(hue, 0.45), pale or tint(hue, 0.88)
    for k, w in enumerate(ways):
        up = (k % 2 == 0) != turned
        lobe(c, p, w, long, wide, dark if up else pale, hue)
        if signs:
            a = math.radians(w)
            sign(c, (p[0] + at * long * math.cos(a), p[1] + at * long * math.sin(a)), up, r=0.07, width=1.1)


def tag(c, x, y, words, hue=SHORE, w=0.62, h=0.42, fill="white", size="small"):
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.08, color=hue, width=0.9, fill=fill)
    say(c, x, y, words, size=size)


def check():
    a, b = line_of_five()
    assert (round(a, 1), round(b, 1)) == (1981.8, 115.2)
    for r in BANDS.values():
        if r["off_the_line"]:
            q = int(r["charge"])
            assert abs(float(r["band_per_cm"]) - (a + b * q) - float(r["off_the_line"])) < 0.06
    m, n = 12.0, 15.994915
    f = math.sqrt((m + n) / (m * n) / ((13.003355 + n) / (13.003355 * n)))
    assert all(abs(BAND[k] / f - HEAVY[k]) < 1 for k in BAND)
    for r in THREE:
        assert abs((float(r["high_band"]) + 2 * float(r["low_band"])) / 3 - float(r["mean"])) < 0.6
    for shape, total in ((FAC, 3), (MER, 3), (CIS, 4)):
        assert abs(sum(s for _, s in shape) - total) < 1e-9
    print("the bands of Chapter 3: checked")


if __name__ == "__main__":
    check()
