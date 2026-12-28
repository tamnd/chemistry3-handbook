"""I3, Chapter 11: hills and bands. fig:cbn-hill, fig:cbn-two-hills, fig:cbn-bands, fig:cbn-moment. Only the first pass of a hill has a measured height; the other passes are
grey bands, and the valleys are sketches. The places of the bands are measured, their heights and widths are ours."""

import math

from _i3 import GIFT, METAL, OTHER, PHOSPHINE, SHORE, ce, page, panel, say
from _i3_03 import Ruler
from _i3_11 import BARRIERS, HOT, IRIDIUM, METHYL, height
from chb.figlib import FULL, figure, tint


def path(points, n=24):
    """A smooth line through valleys and passes, flat at each of them."""
    out = []
    for (x0, y0), (x1, y1) in zip(points, points[1:], strict=False):
        out += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * (1 - math.cos(math.pi * k / n)) / 2) for k in range(n)]
    return [*out, points[-1]]


def fog(c, x, a, b, w=0.55):
    """A pass whose height is not known: a grey band from a to b."""
    c.rounded_rect(x - w, a, x + w, b, 0.1, color=SHORE, width=0.8, fill=tint(SHORE, 0.62), dash="dashed")
    say(c, x, b - 0.28, "?", color="mutedtext")


def climb(c, x, a, b, words, hue, at=0.14, side="right", y=None):
    c.arrow((x, a), (x, b - 0.04), color=hue, width=1.6)
    say(c, x + (at if side == "right" else -at), y or (a + b) / 2, words, pos=side, color=hue)


@figure("i3-11-hill-of-the-wheel", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="The way of one turn at 185 degrees Celsius with 1 mol per litre of iodomethane. From the square a first pass 126 kJ per mol high. Behind it lie three more passes as grey bands with a question "
            "mark, all lower than the first one. The valleys are sketched.")
def hill(c):
    page(c, FULL, 2.6)
    _, dh, ds = BARRIERS[4]
    top = height(dh, ds, HOT)
    assert abs(top - 125.6) < 0.05
    Y = lambda e: 1.75 + 0.0315 * e
    pts = [(0.5, 0), (1.3, 0), (3.3, top), (4.75, 30), (6.05, 66), (7.3, 12), (8.6, 52), (9.85, -5), (11.05, 48), (12.3, -22), (13.0, -22)]
    line = path(pts)
    cut = next(k for k, p in enumerate(line) if p[0] >= 3.35)
    for x in (6.05, 8.6, 11.05):
        fog(c, x, Y(28), Y(100))
    c.path([(x, Y(e)) for x, e in line[:cut]], color=METAL, width=2.4)
    c.path([(x, Y(e)) for x, e in line[cut:]], color=METAL, width=1.6, dash="dashed")
    c.segment((1.3, Y(0)), (3.3, Y(0)), color=SHORE, width=0.9, dash="dashed")
    c.segment((3.3, Y(top)), (13.0, Y(top)), color=SHORE, width=0.9, dash="dashed")
    c.arrow((3.3, Y(0)), (3.3, Y(top) - 0.05), color=OTHER, width=1.6)
    say(c, 2.05, Y(75), "126 kJ/mol", pos="left", color=OTHER)
    say(c, 13.0, Y(top) + 0.3, "the other passes are lower: we do not know how much", pos="left", color="mutedtext")
    for x, e, words in ((1.0, 0, "square"), (4.75, 30, "methyl"), (7.3, 12, "acetyl"), (9.85, -5, "+ " + ce("CO")), (12.4, -22, "square")):
        say(c, x, Y(e) - 0.36, words, color=METAL)
    for x, words in ((3.3, ce("CH3I") + " comes"), (6.05, "methyl moves"), (8.6, ce("CO") + " comes"), (11.05, ce("CH3COI") + " leaves")):
        say(c, x, 0.32, words, size="small")


@figure("i3-11-rhodium-against-iridium", size=(FULL, 2.95), aspect="auto", kind="energy-profile",
        alt="Two hills at 25 degrees Celsius in dichloromethane, each with three valleys. With rhodium the first pass is 98 kJ per mol high and the second one is a grey band lower than it. With iridium the "
            "first pass is 87 high, the methyl complex lies in a deep valley, and the climb out of it is the longest one.")
def two_hills(c):
    page(c, FULL, 2.95)
    first = [height(dh, ds, 298.15) for dh, ds in ((BARRIERS[3][1], BARRIERS[3][2]), IRIDIUM)]
    assert [round(v, 1) for v in first] == [97.7, 87.3]
    Y = lambda e: 2.95 + 0.033 * e
    shapes = (([(0.35, 0), (0.9, 0), (2.3, first[0]), (3.55, 22), (4.65, 62), (5.75, -12), (6.2, -12)], (28, 90), "rhodium", METAL),
              ([(0.35, 0), (0.9, 0), (2.3, first[1]), (3.55, -42), (4.65, 72), (5.75, -24), (6.2, -24)], (55, 100), "iridium", PHOSPHINE))
    for x, (pts, band, name, hue) in zip((0.1, 6.88), shapes, strict=True):
        panel(c, x, 0.1, x + 6.48, 7.4, name)
        line = path([(x + a, b) for a, b in pts])
        cut = next(k for k, p in enumerate(line) if p[0] >= x + 2.35)
        fog(c, x + 4.65, Y(band[0]), Y(band[1]))
        c.path([(a, Y(b)) for a, b in line[:cut]], color=hue, width=2.4)
        c.path([(a, Y(b)) for a, b in line[cut:]], color=hue, width=1.6, dash="dashed")
        c.segment((x + 0.9, Y(0)), (x + 2.3, Y(0)), color=SHORE, width=0.9, dash="dashed")
        longest = name == "rhodium"
        climb(c, x + 2.3, Y(0), Y(pts[2][1]), f"{pts[2][1]:.0f}", OTHER if longest else "mutedtext", side="left", y=Y(24))
        say(c, x + 0.75, Y(0) - 0.36, "square")
        say(c, x + 3.55, Y(pts[3][1]) - 0.36, "methyl")
        say(c, x + 5.6, Y(pts[5][1]) - 0.36, "acetyl")
        if not longest:
            c.segment((x + 3.55, Y(-42)), (x + 4.65, Y(-42)), color=SHORE, width=0.9, dash="dashed")
            climb(c, x + 4.65, Y(-42), Y(55), "", OTHER)
        at = pts[1] if longest else pts[3]
        c.circle((x + (at[0] - 0.15 if longest else at[0]), Y(at[1]) + 0.14), 0.14, fill=GIFT, color=GIFT, width=1.0)
    c.circle((3.7, 0.5), 0.14, fill=GIFT, color=GIFT, width=1.0)
    say(c, 0.35, 0.5, "red: the longest climb", pos="right", size="small", color=OTHER)
    say(c, 3.95, 0.5, "the metal waits", pos="right", size="small", color=GIFT)
    say(c, 13.1, 0.5, "heights in kJ/mol, at 25 °C", pos="left", size="small", color="mutedtext")


SPECTRA = (("the square", ((2059, 1), (1988, 1)), METAL), ("methyl complex", ((2104, 1), (2060, 1)), OTHER), ("acetyl complex", ((2088, 1), (1694, 0.6)), METHYL))


@figure("i3-11-bands-of-the-reactor", size=(FULL, 2.8), aspect="auto", kind="spectrum",
        alt="Three spectra one below the other, from 2150 to 1650 per centimetre. The square has bands at 2059 and 1988, the methyl complex at 2104 and 2060, the acetyl complex at 2088 and 1694. The "
            "heights are not measured.")
def bands(c):
    page(c, FULL, 2.8)
    r = Ruler(c, 3.0, 13.2, 2150, 1650, 1.1)
    r.axis(range(2100, 1650, -100), "wavenumber in cm⁻¹; the heights are not measured", size="normalsize")
    for t in range(2150, 1649, -50):
        c.segment((r.at(t), 1.1), (r.at(t), 6.6), color="light", width=0.6)
    for k, (name, places, hue) in enumerate(SPECTRA):
        y = 5.0 - 1.95 * k
        r.hills(places, 1.05, y=y, half=6, hue=hue, top=1)
        c.segment((3.0, y), (13.2, y), color="ink", width=0.7)
        say(c, 0.15, y + 0.4, name, pos="right", color=hue)
        for n, (b, h) in enumerate(places):
            left = n == 0 or b < 1700
            say(c, r.at(b) + (-0.22 if left else 0.24), y + (0.85 if b > 1700 else 0.72), str(b), pos="left" if left else "right", size="small")
    say(c, r.at(1694) - 0.3, 1.1 + 0.3, "C=O of acetyl", pos="left", size="small", color="mutedtext")


@figure("i3-11-seen-for-a-moment", size=(FULL, 2.7), aspect="auto", kind="spectrum",
        alt="Above, what the instrument shows: a small bump at 2104 and two strong bands at 2059 and 1988. Below, the two parts: the methyl complex with 2104 and 2060, the square with 2059 and 1988. The bump "
            "is drawn much too high.")
def moment(c):
    page(c, FULL, 2.7)
    r = Ruler(c, 3.0, 13.2, 2130, 1960, 1.1)
    r.axis((2120, 2080, 2040, 2000, 1960), "wavenumber in cm⁻¹", size="normalsize")
    square, methyl = ((2059, 1), (1988, 1)), ((2104, 0.16), (2060, 0.16))
    r.hills((*square, *methyl), 1.75, y=4.35, half=5, hue=METAL, top=1.16)
    r.hills(square, 1.5, y=1.1, half=5, hue=METAL, top=1)
    r.hills(methyl, 1.5, y=1.1, half=5, hue=OTHER, top=1, width=2.0)
    c.segment((3.0, 4.35), (13.2, 4.35), color="ink", width=0.7)
    say(c, 0.15, 5.1, "what one sees", pos="right")
    say(c, 0.15, 2.2, "the square", pos="right", color=METAL)
    say(c, 0.15, 1.65, "methyl complex", pos="right", color=OTHER)
    say(c, r.at(2104), 5.98, "a small bump, 2104", color=OTHER)
    say(c, r.at(2104), 5.52, "drawn too high", color="mutedtext")
    c.arrow((r.at(2104), 5.28), (r.at(2104), 4.75), color=OTHER, width=1.4)
    say(c, r.at(2059) + 0.45, 5.75, "2059", pos="right", size="small")
    say(c, r.at(1988) + 0.45, 5.6, "1988", pos="right", size="small")
    say(c, r.at(2059) + 0.55, 2.2, "2060 hides here", pos="right", color=OTHER)
    c.arrow((r.at(2059) + 0.5, 2.05), (r.at(2060) + 0.12, 1.4), color=OTHER, width=1.2)
