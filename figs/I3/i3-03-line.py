"""I3, Chapter 3, Section 3: the band and the charge. fig:cbo-spring, fig:cbo-ruler, fig:cbo-line, fig:cbo-slide, fig:cbo-check-place,
fig:cbo-tetrahedra, fig:cbo-heavy.

All bands come from data/I3/carbonyl-bands. The widths of the drawn hills are ours. slide-the-charge is the still picture of
interactive/slide-the-charge."""

import math

from _i3 import CARBON, GIFT, METAL, OTHER, OXYGEN, SHORE, bold, ce, page, panel, say, span
from _i3_03 import BAND, CLOUD, FIVE, HEAVY, SHARE, Ruler, ball, bonds, co, line_of_five, metal, pi_star
from chb.figlib import FULL, figure, tint

BASE, SLOPE = line_of_five()
FOURS = (("Ni(CO)4", "Ni(CO)4", 0), ("[Co(CO)4]^-", "[Co(CO)4]-", -1), ("[Fe(CO)4]^2-", "[Fe(CO)4]2-", -2))
TOWER = "#B45309"                                                       # the tetrahedra
CHARGES = {-2: r"$2-$", -1: r"$1-$", 0: "$0$", 1: r"$1+$", 2: r"$2+$"}


def spring(c, a, b, y, turns=6, high=0.24, hue=METAL, width=1.6):
    n = 40 * turns
    lead = 0.12
    pts = [(a, y)]
    for k in range(n + 1):
        t = k / n
        pts.append((a + lead + (b - a - 2 * lead) * t, y + high * math.sin(2 * math.pi * turns * t)))
    pts.append((b, y))
    c.path(pts, color=hue, width=width)


@figure("i3-03-spring-between-two-atoms", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Two panels. Left carbon and oxygen with a strong spring between them, a band at 2143 and a stiffness of 1855 newton per metre. Right the same pair on chromium "
            "with a thinner spring, a band at 2000 and a stiffness of 1616.")
def two_balls(c):
    page(c, FULL, 1.75)
    y = 2.3
    for x0, title, band, k, width in ((0.1, "by itself", 2143, 1855, 3.0), (6.83, "on chromium", 2000, 1616, 1.5)):
        panel(c, x0, 0.12, x0 + 6.53, 4.33, title)
        a, b = x0 + 2.45, x0 + 4.95
        if x0 > 1:
            bonds(c, (x0 + 0.95, y), (a, y), 1, width=2.2)
            metal(c, (x0 + 0.95, y), r=0.4, sign="Cr")
        spring(c, a + 0.3, b - 0.32, y, width=width)
        ball(c, (a, y), 0.32, CARBON, "C")
        ball(c, (b, y), 0.36, OXYGEN, "O")
        for x in (a, b):
            c.arrow((x, y + 0.65), (x + 0.45, y + 0.65), color="ink", width=1.1)
            c.arrow((x, y + 0.65), (x - 0.45, y + 0.65), color="ink", width=1.1)
        say(c, x0 + 3.26, 1.25, f"band {band} cm⁻¹")
        say(c, x0 + 3.26, 0.65, bold(f"stiffness {k} N/m"))


@figure("i3-03-ruler-of-stiffness", size=(FULL, 2.25), aspect="auto", kind="graph",
        alt="A ruler from 0.55 to 1.1, the stiffness as a share of the free molecule. Octahedra: 0.67 titanium 2-, 0.75 vanadium 1-, 0.87 chromium, 0.96 manganese 1+, 1.06 "
            "iron 2+, which lies above the free molecule. Tetrahedra: 0.72 iron 2-, 0.78 cobalt 1-, 0.92 nickel. On two metals 0.73, on three metals 0.57.")
def ruler(c):
    page(c, FULL, 2.25)
    x = lambda s: 2.75 + (s - 0.55) / 0.55 * 10.3
    c.segment((2.6, 0.95), (13.2, 0.95), color="ink", width=0.9)
    for k in range(6, 12):
        c.segment((x(k / 10), 0.95), (x(k / 10), 0.85), color="ink", width=0.9)
        say(c, x(k / 10), 0.62, f"${k / 10:.1f}$", size="small")
    say(c, 7.9, 0.2, "stiffness, as a share of the free molecule", size="small")
    c.segment((x(1), 0.95), (x(1), 5.15), color=SHORE, width=1.2, dash="dashed")
    say(c, x(1), 5.4, "free " + ce("CO"), size="small", color="mutedtext")
    rows = ((4.35, "six on one metal", GIFT, "circle", [(n, SHARE[k], -1 if k.startswith("[Mn") else 1) for n, k, _ in FIVE]),
            (2.95, "four on one metal", TOWER, "square", [(n, SHARE[k], -1 if k.startswith("[Co") else 1) for n, k, _ in FOURS]))
    for y, name, hue, mark, points in rows:
        say(c, 0.1, y, bold(name), pos="right", size="small", color=hue)
        c.segment((2.95, y), (13.2, y), color="light", width=0.8)
        for n, s, up in points:
            p = (x(s), y)
            if mark == "circle":
                c.circle(p, 0.12, fill=hue, color=hue)
            else:
                c.rounded_rect(p[0] - 0.12, y - 0.12, p[0] + 0.12, y + 0.12, 0.01, fill=hue, color=hue)
            say(c, x(s) - (0.12 if "Mn" in n else 0), y + 0.42 * up, ce(n), size="small")
    y = 1.65
    say(c, 0.1, y, bold("on more metals"), pos="right", size="small", color=OTHER)
    c.segment((2.95, y), (13.2, y), color="light", width=0.8)
    for band, words, pos in ((1826, "on two", "right"), (1620, "on three", "right")):
        s = (band / 2143) ** 2
        c.polygon([(x(s) - 0.15, y - 0.12), (x(s) + 0.15, y - 0.12), (x(s), y + 0.16)], fill=OTHER, color=OTHER)
        say(c, x(s) + 0.25, y + 0.28, words, pos=pos, size="small")


def chart(c, x0, x1, y0, y1, low=1700, high=2250, step=100, words="band in cm⁻¹", foot="charge of the complex"):
    """Axes: the charge to the right, the band upward. Gives the two rules."""
    x = lambda q: x0 + (q + 2.45) / 4.9 * (x1 - x0)
    y = lambda b: y0 + (b - low) / (high - low) * (y1 - y0)
    c.arrow((x0, y0), (x1 + 0.1, y0), color="ink", width=1.0)
    c.arrow((x0, y0), (x0, y1 + 0.15), color="ink", width=1.0)
    for b in range(low, high, step):
        c.segment((x0, y(b)), (x0 - 0.1, y(b)), color="ink", width=0.9)
        say(c, x0 - 0.17, y(b), f"${b}$", pos="left", size="small")
    say(c, x0 + 0.15, y1 + 0.15, words, pos="right", size="small")
    if foot:
        for q, w in CHARGES.items():
            c.segment((x(q), y0), (x(q), y0 - 0.1), color="ink", width=0.9)
            say(c, x(q), y0 - 0.33, w, size="small")
        say(c, (x0 + x1) / 2, y0 - 0.8, foot, size="small")
    return x, y


@figure("i3-03-line-of-the-charge", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="The band of five octahedra against the charge: 1747 for titanium 2-, 1860 for vanadium 1-, 2000 for chromium, 2098 for manganese 1+, 2204 for iron 2+. A straight line "
            "goes through them. Below, the distance of each point from the line: minus 4, minus 7, plus 18, plus 1, minus 8.")
def line(c):
    page(c, FULL, 3.2)
    x, y = chart(c, 1.4, 12.9, 3.0, 7.7, foot="")
    c.segment((x(-2.3), y(BASE - 2.3 * SLOPE)), (x(2.3), y(BASE + 2.3 * SLOPE)), color=SHORE, width=1.6)
    for n, k, q in FIVE:
        c.circle((x(q), y(BAND[k])), 0.12, fill=GIFT, color=GIFT)
        say(c, x(q) + 0.28, y(BAND[k]) - 0.2, ce(n) + f"\\quad {BAND[k]:.0f}", pos="right") if q < 2 else say(c, x(q) - 0.3, y(BAND[k]) + 0.22, f"{BAND[k]:.0f}\\quad " + ce(n), pos="left")
    say(c, 3.1, 6.2, r"slope: 115 cm⁻¹ for each charge", pos="right", color="mutedtext")
    mid, unit = 1.65, 0.035
    c.segment((1.4, mid), (12.9, mid), color=SHORE, width=1.3)
    for _, k, q in FIVE:
        off = BAND[k] - BASE - SLOPE * q
        c.polygon([(x(q) - 0.16, mid), (x(q) + 0.16, mid), (x(q) + 0.16, mid + unit * off), (x(q) - 0.16, mid + unit * off)], fill=tint(GIFT, 0.45), color=GIFT, width=0.9)
        say(c, x(q) + 0.3, mid + (0.25 if off > 0 else -0.25), f"${off:+.0f}$", pos="right", size="small")
        say(c, x(q), 0.72, CHARGES[q], size="small")
    say(c, 1.3, mid, "line", pos="left", size="small", color="mutedtext")
    say(c, 1.55, 2.45, "how far off the line, in cm⁻¹", pos="right", size="small")
    say(c, 7.15, 0.25, "charge of the complex", size="small")


@figure("i3-03-check-place-a-complex", size=(FULL, 2.35), aspect="auto", kind="graph",
        alt="The line of the charge without points, from 2- to 2+. Three dashed lines go across at the bands A 2094, B 1860 and C 1747.")
def place(c):
    page(c, FULL, 2.35)
    x, y = chart(c, 1.4, 12.4, 1.15, 5.55)
    c.segment((x(-2.3), y(BASE - 2.3 * SLOPE)), (x(2.3), y(BASE + 2.3 * SLOPE)), color=SHORE, width=1.8)
    for name, band in (("A", 2094), ("B", 1860), ("C", 1747)):
        c.segment((1.4, y(band)), (12.4, y(band)), color=GIFT, width=1.2, dash="dashed")
        say(c, 12.5, y(band), bold(name) + f" {band}", pos="right", size="small", color=GIFT)


@figure("i3-03-tetrahedra-have-their-own-line", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Bands against the charge. Pale: the five octahedra with their straight line. Squares: Ni(CO)4 at 2057 for charge 0, the cobalt ion at 1890 for 1-, the iron ion at 1815 "
            "for 2-. The first step is 167, the second 75.")
def tetrahedra(c):
    page(c, FULL, 2.6)
    x, y = chart(c, 1.4, 12.9, 1.15, 6.15)
    c.segment((x(-2.3), y(BASE - 2.3 * SLOPE)), (x(2.3), y(BASE + 2.3 * SLOPE)), color=tint(GIFT, 0.6), width=1.4)
    for _, k, q in FIVE:
        c.circle((x(q), y(BAND[k])), 0.1, fill="white", color=tint(GIFT, 0.35), width=1.4)
    say(c, x(1) + 0.35, y(2098) - 0.32, "octahedra, six " + ce("CO"), pos="right", color=GIFT)
    pts = [(x(q), y(BAND[k])) for _, k, q in FOURS]
    c.path(pts, color=TOWER, width=1.4)
    for (n, k, q), p in zip(FOURS, pts, strict=True):
        c.rounded_rect(p[0] - 0.12, p[1] - 0.12, p[0] + 0.12, p[1] + 0.12, 0.01, fill=TOWER, color=TOWER)
        dx, dy, pos = {0: (-0.1, 0.42, "left"), -1: (0.25, 0.45, "left"), -2: (0.3, 0.62, "center")}[q]
        say(c, p[0] + dx, p[1] + dy, ce(n) + f"\\ {BAND[k]:.0f}", pos=pos, color=TOWER)
    for (a, b), w in zip(((0, 1), (1, 2)), ("167", "75"), strict=True):
        p, o = pts[a], pts[b]
        c.segment(o, (p[0], o[1]), color=SHORE, width=0.9, dash="dashed")
        span(c, p[0], o[1] + 0.02, p[1] - 0.14, bold(w), hue=TOWER)


@figure("i3-03-heavy-carbon-shift", size=(FULL, 2.0), aspect="auto", kind="spectrum",
        alt="Two spectra. Left the free molecule: a band at 2143 with carbon-12 and at 2095 with carbon-13. Right chromium hexacarbonyl: 2000 and 1955. The bands with carbon-13 are "
            "dashed and computed.")
def heavy(c):
    page(c, FULL, 2.0)
    for x0, title, key in ((0.1, "free " + ce("CO"), "CO"), (6.83, "$\\mathbf{Cr(CO)_6}$", "Cr(CO)6")):
        panel(c, x0, 0.05, x0 + 6.53, 5.0, title)
        a, b = BAND[key], HEAVY[key]
        top = 50 * round((a + b) / 100) + 100
        r = Ruler(c, x0 + 0.4, x0 + 6.13, top, top - 200, 1.2)
        r.hills([(b, 1)], 2.0, half=5, hue=OTHER, fill=0.92, dash="dashed")
        r.hills([(a, 1)], 2.0, half=5)
        r.axis((top - 50, top - 100, top - 150))
        say(c, r.at(a), 3.72, f"{a:.0f}", color=GIFT)
        say(c, r.at(b), 3.72, f"{b:.0f}", color=OTHER)
        say(c, r.at(a) + 0.5, 4.14, r"${}^{12}\mathrm{C}$, measured", pos="left", color=GIFT, size="small")
        say(c, r.at(b) - 0.5, 4.14, r"${}^{13}\mathrm{C}$, computed", pos="right", color=OTHER, size="small")


@figure("i3-03-slide-the-charge", size=(FULL, 2.5), aspect="auto", kind="orbital",
        alt="Three charges side by side: 2- with titanium, 0 with chromium, 2+ with iron. From left to right the empty cloud of carbon monoxide holds less, the bond from metal to "
            "carbon gets thinner, the bond from carbon to oxygen thicker, and the band goes from 1747 to 2000 to 2204.")
def slide(c):
    page(c, FULL, 2.5)
    r = Ruler(c, 0.7, 12.76, 2250, 1700, 1.05)
    r.axis((2200, 2100, 2000, 1900, 1800, 1700))
    for x0, sign_, q, band, full in ((0.1, "Ti", "2-", 1747, 1.0), (4.58, "Cr", "0", 2000, 0.5), (9.06, "Fe", "2+", 2204, 0.12)):
        panel(c, x0, 2.55, x0 + 4.3, 6.2, "charge $" + q + "$")
        y = 4.3
        m, p = (x0 + 0.8, y), (x0 + 2.25 + 0.2 * (0.5 - full), y)
        o = (p[0] + 1.15, y)
        light = 0.3 + 0.62 * (1 - full)
        pi_star(c, p, o, big=0.5, small=0.36, long=0.95, dark=tint(CLOUD, light), pale=tint(CLOUD, light), signs=False)
        c.segment(m, p, color="#64748B", width=1.4 + 3.4 * full)
        co(c, p, 0, far=1.15, r=0.2, lines=2)
        c.segment(p, o, color="#64748B", width=1.4 + 3.4 * (1 - full))
        ball(c, p, 0.2, CARBON, "C", size="scriptsize")
        ball(c, o, 0.216, OXYGEN, "O", size="scriptsize")
        metal(c, m, r=0.34, sign=sign_)
        say(c, x0 + 2.15, 2.85, bold(str(band)), color=GIFT)
        c.segment((r.at(band), 1.05), (r.at(band), 1.75), color=GIFT, width=3.0)
        say(c, r.at(band), 2.02, f"${q}$", size="small", color=GIFT)
