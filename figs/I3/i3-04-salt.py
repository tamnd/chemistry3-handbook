"""I3, Chapter 4, Section 1: the salt of Zeise and its relative with two platinum atoms. fig:hap-opening, fig:hap-three-views,
fig:hap-flat-or-upright, fig:hap-two-platinum, fig:hap-chloride-ends, fig:hap-check-count."""

import math

from _i3 import CHLORINE, GIFT, METAL, bold, ce, page, panel, say, sheet
from _i3_complex import Mol, draw, laid, seen
from _i3_held import ACROSS_CHLORIDE, ACROSS_ETHENE, ENDS, upright
from _i3_numbers import PLATINUM_PAIR

from chb.figlib import FULL, figure, tint

COLOURS = "real"
YELLOW, OCHRE = "#F3D35B", "#A9831A"
SALT = r"$\mathrm{K[PtCl_3(C_2H_4)]\cdot H_2O}$"


def needle(c, x, y, angle, long, wide):
    u = (math.cos(math.radians(angle)), math.sin(math.radians(angle)))
    w = (-u[1], u[0])
    at = lambda s, t: (x + s * u[0] + t * w[0], y + s * u[1] + t * w[1])
    h, b = long / 2, wide / 2
    c.polygon([at(-h, -0.3 * b), at(-h + 0.6 * wide, -b), at(h - 0.6 * wide, -b), at(h, -0.3 * b), at(h, 0.3 * b), at(h - 0.6 * wide, b), at(-h + 0.6 * wide, b),
               at(-h, 0.3 * b)], fill=YELLOW, color=OCHRE, width=0.9)
    c.segment(at(-h + 0.6 * wide, 0.15 * b), at(h - 0.6 * wide, 0.15 * b), color=OCHRE, width=0.6)


HEAP = ((-1.1, 0.35, 28, 2.1), (0.75, 0.6, -38, 2.2), (-0.2, 0.75, 72, 1.7), (-0.9, -0.35, -14, 2.3), (0.95, -0.25, 16, 2.2), (0.05, -0.05, 51, 2.3), (0.2, -0.75, -4, 2.5),
        (-1.25, -0.8, 40, 1.5), (1.35, -0.85, -52, 1.4))


def heap(c, x, y, s=1.0):
    for a, b, angle, long in HEAP:
        needle(c, x + s * a, y + s * b, angle, s * long, 0.2 * s)


def ethene():
    m = Mol().atom("C", (0, -0.67, 0)).atom("C", (0, 0.67, 0), 0)
    for k, s in enumerate((-1, 1)):
        for t in (-0.92, 0.92):
            m.atom("H", (t, 1.24 * s, 0), k)
    return m


@figure("i3-04-opening-yellow-needles", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="An old label with a double border. Left a small heap of yellow needles. An arrow goes to three small molecules of ethene, the gas that sits in them. "
            "Below stands the formula of the salt.")
def opening(c):
    page(c, FULL, 2.4)
    paper = "#FBF6E6"
    c.rounded_rect(0.15, 0.15, 13.3, 5.95, 0.25, color=OCHRE, width=1.6, fill=paper)
    c.rounded_rect(0.35, 0.35, 13.1, 5.75, 0.18, color=OCHRE, width=0.7, fill=None)
    heap(c, 3.2, 3.3, 1.05)
    say(c, 3.2, 1.55, "yellow needles")
    for x, y, turn, tilt in ((9.0, 4.35, 15, 35), (11.2, 3.75, -30, 60), (9.45, 2.75, 40, 70)):
        draw(c, (x, y), ethene(), turn, tilt, 0.6)
    say(c, 10.1, 1.55, "the gas that sits in them: ethene")
    c.arrow((5.4, 3.4), (7.4, 3.4), color="mutedtext", width=1.4)
    c.segment((1.0, 1.15), (12.45, 1.15), color=OCHRE, width=0.7)
    say(c, 6.72, 0.76, SALT)


@figure("i3-04-zeise-three-views", size=(FULL, 2.4), aspect="auto", kind="three-views",
        alt="Three panels. The needles are yellow. The ion has platinum in the middle of three chlorides and one ethene. The formula has three parts: a potassium "
            "ion, the ion with platinum, and one molecule of water.")
def views(c):
    page(c, FULL, 2.4)
    for x0, x1, title in ((0.1, 4.3, "the needles"), (4.5, 8.95, "the ion"), (9.15, 13.36, "the formula")):
        panel(c, x0, 0.1, x1, 5.95, title)
    heap(c, 2.2, 3.05)
    say(c, 2.2, 0.75, "what you see", color="mutedtext")
    draw(c, (6.55, 3.2), upright(), 24, 28, 0.68, letters=("Cl",))
    say(c, 6.72, 0.75, "what nobody sees", color="mutedtext")
    say(c, 11.25, 4.5, SALT)
    for k, (f, words) in enumerate((("$\\mathrm{K^+}$", "potassium ion"), ("$\\mathrm{[PtCl_3(C_2H_4)]^-}$", "Zeise's anion"), ("$\\mathrm{H_2O}$", "one water"))):
        y = 3.55 - 0.95 * k
        say(c, 11.25, y, f)
        say(c, 11.25, y - 0.4, words, size="footnotesize", color="mutedtext")
    say(c, 11.25, 0.55, "what we write", color="mutedtext")


def floor(c, o, k, turn, tilt, half=2.75):
    """The plane of the square, as a light field."""
    pts = [seen(p, turn, tilt) for p in ((half, half, 0), (half, -half, 0), (-half, -half, 0), (-half, half, 0))]
    c.polygon([(o[0] + k * p[0], o[1] + k * p[1]) for p in pts], fill=tint(GIFT, 0.92), color=tint(GIFT, 0.55), width=0.9)


@figure("i3-04-flat-or-upright", size=(FULL, 2.4), aspect="auto", kind="molecule-3d",
        alt="Two drawings of platinum with three chlorides in a tinted plane. Left the two carbon atoms of ethene lie in the plane. Right one carbon atom stands above "
            "the plane and the other one below it.")
def flat(c):
    page(c, FULL, 2.4)
    for x0, title, low in ((0.1, "flat: in the plane", True), (6.83, "upright: across the plane", False)):
        panel(c, x0, 0.1, x0 + 6.53, 5.95, title)
        o = (x0 + 3.2, 3.0)
        floor(c, o, 0.76, 24, 28)
        draw(c, o, upright(low), 24, 28, 0.76, letters=("Cl",))
        say(c, x0 + 3.26, 0.5, "the tinted field is the plane of the square", size="footnotesize", color="mutedtext")


def pair():
    """The molecule with the line of the metals on y and the plane of the squares at z = 0."""
    p = [w for _, w in PLATINUM_PAIR[0]]
    a, b = p[6], p[3]
    up = (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
    return laid(PLATINUM_PAIR, tuple(u / 2 for u in a), a, up)


@figure("i3-04-two-platinum-with-ethene", size=(FULL, 2.4), aspect="auto", kind="molecule-3d",
        alt="A molecule from a crystal: two platinum atoms with two chlorine atoms between them, one more chlorine at each, and an ethene at each, on opposite sides. "
            "The two carbon atoms of each ethene stand above and below the plane.")
def two(c):
    page(c, FULL, 2.4)
    o = (6.73, 3.1)
    turn, tilt, k = 22, 20, 1.05
    m = pair()
    at = draw(c, o, m, turn, tilt, k, letters=("Cl",), size=0.92)
    for a, b in ((4, 5), (8, 9)):
        x, y = (at[a][0] + at[b][0]) / 2, (at[a][1] + at[b][1]) / 2
        s = 1 if x > o[0] else -1
        say(c, x + 0.6 * s, y, "ethene", pos="right" if s > 0 else "left")
    say(c, 6.73, 0.35, "each ethene stands across the plane of its square", color="mutedtext")


@figure("i3-04-chloride-ends-and-bridges", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="A scale from 224 to 240 pm with nine points in three rows. At the end: 225.7, 226.1, 227.4. In the bridge, across from chloride: 232.4, 232.5, 232.8. In "
            "the bridge, across from ethene: 236.3, 236.6, 237.6.")
def ends(c):
    page(c, FULL, 2.1)
    x = lambda d: 5.0 + 0.49 * (d - 224)
    for d in range(224, 241, 2):
        c.segment((x(d), 1.05), (x(d), 4.95), color="light", width=0.7)
        say(c, x(d), 0.75, f"${d}$", size="footnotesize")
    c.segment((x(224), 1.05), (x(240), 1.05), color="ink", width=0.9)
    say(c, x(232), 0.3, "distance from platinum to chlorine, pm")
    rows = (("at the end", ENDS, METAL), ("in the bridge, across", ACROSS_CHLORIDE, CHLORINE), ("in the bridge, across", ACROSS_ETHENE, GIFT))
    for k, (words, values, hue) in enumerate(rows):
        y = 4.35 - 1.2 * k
        say(c, 4.7, y + (0.2 if k else 0), words, pos="left")
        if k:
            say(c, 4.7, y - 0.22, ("", "from chloride", "from ethene")[k], pos="left")
        mean = sum(values) / 3
        c.segment((x(mean), y - 0.3), (x(mean), y + 0.3), color=hue, width=1.4)
        for v in values:
            c.circle((x(v), y), 0.1, fill=tint(hue, 0.35), color=hue, width=1.0)
        say(c, x(mean), y + 0.52, f"mean {mean:.1f}", size="footnotesize", color=hue)


@figure("i3-04-check-count-zeise", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Two empty sheets for a count, with lines for the metal, the neighbours, bonds to metals, the charge and the total. Left for one platinum of the molecule with "
            "two, right for the ion with carbon monoxide.")
def count(c):
    page(c, FULL, 2.2)
    line = r"\underline{\hspace{0.8cm}}"
    for x0, word, f, note in ((0.3, "1", ce("Pt2Cl4(C2H4)2"), "count for one platinum"), (7.0, "2", ce("[PtCl3(CO)]^-"), "a relative of Zeise's anion")):
        say(c, x0, 5.2, bold(word), pos="right")
        say(c, x0 + 0.5, 5.2, f, pos="right")
        say(c, x0, 4.68, note, pos="right", color="mutedtext", size="footnotesize")
        sheet(c, x0, 4.35, "", [(w, line) for w in ("metal", "neighbours", "bonds to metals", "charge")], w=6.1, h=0.74)


