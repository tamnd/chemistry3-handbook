"""I3, Chapter 1, Sections 1 and 2: the tied drawing and the sandwich, and what was measured. fig:snd-looked-for, fig:snd-first-drawing,
fig:snd-fall-apart, fig:snd-side-by-side, fig:snd-one-kind, fig:snd-no-moment, fig:snd-no-dipole, fig:snd-check-which."""

import math

from _i3 import (
    EDGE,
    HYDROGEN,
    METAL,
    OTHER,
    SHORE,
    SOFT,
    bold,
    ce,
    flight,
    page,
    panel,
    say,
)
from _i3_01 import five, sandwich, tied
from _i3_complex import draw
from chb.figlib import FULL, figure, tint


def two_rings(c, o, s):
    """The hydrocarbon that was looked for: two rings of five carbon atoms, joined by one bond."""
    for side in (-1, 1):
        mid = (o[0] + 1.6 * s * side, o[1])
        pts = [(mid[0] - side * 0.85 * s * math.cos(2 * math.pi * k / 5), mid[1] + 0.85 * s * math.sin(2 * math.pi * k / 5)) for k in range(5)]
        c.path(pts, color=EDGE, width=1.7, closed=True)
        for i, j in ((0, 1), (2, 3)):
            c.segment(*[(pts[k][0] + 0.17 * (mid[0] - pts[k][0]), pts[k][1] + 0.17 * (mid[1] - pts[k][1])) for k in (i, j)], color=EDGE, width=1.7)
    c.segment((o[0] - 0.75 * s, o[1]), (o[0] + 0.75 * s, o[1]), color=EDGE, width=1.7)


@figure("i3-01-what-they-looked-for", size=(FULL, 2.25), aspect="auto", kind="structure",
        alt="Two rows. Duquesne: hoped for a hydrocarbon of two rings of five joined by one bond. England: hoped for amines, a chain of carbon with NH2. Both got "
            "the same formula, FeC10H10.")
def looked_for(c):
    page(c, FULL, 2.25)
    panel(c, 0.1, 2.95, 8.4, 5.6, fill="white")
    panel(c, 0.1, 0.1, 8.4, 2.75, fill="white")
    say(c, 0.35, 5.2, "Duquesne: " + "looked for a hydrocarbon", pos="right")
    say(c, 0.35, 2.35, "England: " + "looked for amines", pos="right")
    two_rings(c, (4.25, 3.95), 0.82)
    zig = [(2.7 + 0.62 * k, 1.15 + 0.36 * (k % 2)) for k in range(4)]
    c.path(zig, color=EDGE, width=1.7)
    c.segment(zig[-1], (zig[-1][0] + 0.5, zig[-1][1] - 0.29), color=EDGE, width=1.7)
    c.label((zig[-1][0] + 0.55, zig[-1][1] - 0.36), r"\mathrm{NH_2}", pos="right", gap=0, color="#1D4ED8")
    panel(c, 10.0, 1.2, 13.35, 4.5, "both found", fill=SOFT)
    say(c, 11.68, 3.05, ce("FeC10H10"), size="large")
    say(c, 11.68, 2.2, "orange, with iron", color="mutedtext")
    c.arrow((8.55, 4.2), (9.85, 3.45), color=METAL, width=1.6)
    c.arrow((8.55, 1.5), (9.85, 2.25), color=METAL, width=1.6)


@figure("i3-01-first-drawing", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Iron in the middle with one line to each of two rings of five carbon atoms. The hydrogen atom on the tied carbon atom has the letter a, the next two "
            "in the ring b, the far two c.")
def first(c):
    page(c, FULL, 1.95)
    tied(c, (4.25, 2.45), 1.03)
    for k, (letter, words) in enumerate((("a", "on the tied carbon atom"), ("b", "one step away"), ("c", "two steps away"))):
        y = 3.95 - 1.1 * k
        c.label((8.95, y), rf"\mathrm{{H_{letter}}}", pos="center", gap=0, color=HYDROGEN)
        say(c, 9.35, y, words, pos="right", size="small")
        say(c, 9.35, y - 0.38, ("2 atoms", "4 atoms", "4 atoms")[k], pos="right", size="small", color="mutedtext")


@figure("i3-01-why-it-should-fall-apart", size=(FULL, 2.15), aspect="auto", kind="story",
        alt="A line of time. 1827, a salt of platinum by Zeise. 1907, methyl compounds of platinum and gold, called a wonderful find. 1955, a review says that such "
            "compounds are much less stable and accessible than those of other metals.")
def fall_apart(c):
    page(c, FULL, 2.15)
    c.arrow((0.4, 3.55), (13.1, 3.55), color=METAL, width=1.6)
    rows = ((2.2, "1827", ("the salt of Zeise:", "platinum with", "carbon on it"), SOFT),
            (6.7, "1907", ("alkyls of platinum", "and gold:", "``a wonderful find''"), SOFT),
            (11.1, "1955", ("a review of the rest:", "``much less stable", "and accessible''"), tint(OTHER, 0.88)))
    for x, year, words, fill in rows:
        c.circle((x, 3.55), 0.11, fill="white", color=METAL, width=1.6)
        say(c, x, 4.05, bold(year))
        c.rounded_rect(x - 2.0, 1.15, x + 2.0, 3.1, 0.12, color=SHORE, width=0.9, fill=fill)
        for k, w in enumerate(words):
            say(c, x, 2.7 - 0.55 * k, w, size="small")
    c.circle((10.0, 3.55), 0.11, fill="#C2410C", color="#C2410C", width=1.0)
    say(c, 8.95, 4.75, "1951: iron with two rings", color="#C2410C")
    c.segment((9.85, 4.5), (9.98, 3.72), color="#C2410C", width=0.9)
    say(c, 0.4, 0.5, "The middle block with carbon on the metal, as it looked then.", pos="right", color="mutedtext", size="small")


@figure("i3-01-two-drawings-side-by-side", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Left, iron tied by one line to each of two rings, with three kinds of hydrogen, a, b and c. Right, iron between two flat rings that lie over each other, "
            "and all ten hydrogen atoms have the letter a.")
def side_by_side(c):
    page(c, FULL, 2.6)
    panel(c, 0.1, 0.1, 7.75, 6.5, "tied")
    panel(c, 7.95, 0.1, 13.36, 6.5, "sandwich")
    tied(c, (3.92, 3.2), 0.87)
    say(c, 3.92, 0.55, "one line to each ring", color="mutedtext", size="small")
    o = (10.65, 3.35)
    for up in (-1, 1):
        mid = (o[0], o[1] + 1.55 * up)
        flat = lambda r, m=mid: [(m[0] + 1.27 * (x - m[0]), m[1] + 0.42 * (y - m[1])) for x, y in five(m, r, 18)]
        ring, out = flat(0.95), flat(1.38)
        for p, q in zip(ring, out, strict=True):
            c.segment(p, q, color=EDGE, width=1.1)
        for p in ring:
            c.segment((o[0] + 0.22 * (p[0] - o[0]), o[1] + 0.3 * up), p, color=SHORE, width=0.9)
        c.path(ring, color=EDGE, width=1.8, closed=True)
        for q in flat(1.84):
            c.label(q, r"\mathrm{H_a}", pos="center", gap=0, color=HYDROGEN)
    c.label(o, r"\mathrm{Fe}", pos="center", gap=0, color=METAL)
    say(c, 10.65, 0.55, "ten equal neighbours of iron", color="mutedtext", size="small")


@figure("i3-01-one-kind-of-hydrogen", size=(FULL, 2.35), aspect="auto", kind="spectrum",
        alt="Three rows on one axis from 2800 to 3200 per centimetre. The tied drawing: a field below 3000 for a and two kinds above 3000 for b and c. The sandwich: "
            "one band above 3000. Measured: one line at 3050.")
def one_kind(c):
    page(c, FULL, 2.35)
    x = lambda w: 12.9 - (w - 2800) / 400 * 8.9                         # as in a printed spectrum: high numbers on the left
    c.arrow((3.8, 0.95), (13.2, 0.95), color="ink", width=0.9)
    for w in (3200, 3100, 3000, 2900, 2800):
        c.segment((x(w), 0.95), (x(w), 0.83), color="ink", width=0.9)
        say(c, x(w), 0.55, str(w), size="small")
    say(c, 0.3, 0.55, "C--H bands, cm$^{-1}$", pos="right", size="small", color="mutedtext")
    c.segment((x(3000), 0.95), (x(3000), 5.55), color=SHORE, width=0.9, dash="dashed")
    say(c, x(3035), 5.7, "flat carbon atoms", size="small", color="mutedtext", pos="left")
    say(c, x(2965), 5.7, "carbon atoms with four bonds", size="small", color="mutedtext", pos="right")
    for y, name in ((4.55, "tied drawing asks"), (3.1, "sandwich asks"), (1.65, "measured")):
        say(c, 0.3, y, bold(name) if name == "measured" else name, pos="right")
    for a, b, words in ((3010, 3110, "b and c"), (2850, 2960, "a")):
        c.rounded_rect(x(b), 4.2, x(a), 4.9, 0.08, color=OTHER, width=0.9, fill=tint(OTHER, 0.82))
        say(c, x((a + b) / 2), 4.55, words)
    c.rounded_rect(x(3110), 2.75, x(3010), 3.45, 0.08, color="#1D4ED8", width=0.9, fill=tint("#1D4ED8", 0.82))
    say(c, x(3060), 3.1, "one")
    c.segment((x(3050), 1.2), (x(3050), 2.15), color="ink", width=2.6)
    say(c, x(3050) + 0.2, 1.8, "3050", pos="right")


@figure("i3-01-no-moment", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Two rows of five boxes with six electrons. Left, one pair and four single electrons, a strong magnet. Right, three pairs and two empty boxes, moment zero.")
def no_moment(c):
    page(c, FULL, 1.6)
    for x, title, held, words in ((3.4, "spread out", ("ud", "u", "u", "u", "u"), "four single electrons: a strong magnet"),
                                  (10.05, "in pairs", ("ud", "ud", "ud", "", ""), "no single electron: moment 0")):
        panel(c, x - 3.25, 0.1, x + 3.25, 3.97, title)
        flight(c, x, 2.25, 5, METAL, held, w=0.78, gap=0.2, side=0.72)
        say(c, x, 1.55, "the five d clouds", color="mutedtext", size="small")
        say(c, x, 0.75, words, size="small")


@figure("i3-01-no-dipole", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Three molecules with arrows from iron to the rings. Straight sandwich: the arrows cancel, sum zero. Bent sandwich: they leave a rest. Tied drawing: zero "
            "or not, it depends on the angle at iron.")
def no_dipole(c):
    page(c, FULL, 2.4)
    hue = "#C2410C"
    k = 0.72
    for i, (title, words) in enumerate((("straight", "sum: zero"), ("bent", "sum: a rest"), ("tied", "it depends on the angle"))):
        x = 2.27 + 4.46 * i
        panel(c, x - 2.17, 0.1, x + 2.17, 6.0, title)
        say(c, x, 0.55, words)
        o = (x, 3.2) if i < 2 else (x, 3.9)
        a = math.radians((0, 24, 28)[i])
        if i < 2:
            draw(c, o, sandwich(hydrogens=False, sticks=False, lean=math.degrees(a)), 0, 14, k)
            ways = [(math.sin(a), s * math.cos(a)) for s in (1, -1)]
            near, far = 0.5, 1.02
        else:
            tied(c, o, 0.6, hydrogens=False, bend=28)
            ways = [(s * math.cos(a), -math.sin(a)) for s in (1, -1)]
            near, far = 0.32, 1.02
        for p, q in ways:
            c.arrow((o[0] + near * p, o[1] + near * q), (o[0] + far * p, o[1] + far * q), color=hue, width=2.0)
        if i == 1:
            c.arrow((o[0] + 0.85, o[1]), (o[0] + 1.75, o[1]), color="#0F6868", width=2.0)
        elif i == 2:
            c.arrow((o[0], o[1] - 0.6), (o[0], o[1] - 1.5), color="#0F6868", width=2.0)


@figure("i3-01-check-which-measurement", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="Three drawings. A, iron tied by one line to each ring. B, a sandwich whose rings open like a book. C, a straight sandwich.")
def which(c):
    page(c, FULL, 2.15)
    for i, name in enumerate("ABC"):
        x = (2.95, 7.95, 11.65)[i]
        half = (2.85, 1.95, 1.65)[i]
        panel(c, x - half, 0.1, x + half, 5.35, name)
        say(c, x, 0.5, ("tied", "bent", "straight")[i], color="mutedtext", size="small")
    tied(c, (2.95, 2.75), 0.64, letters=False)
    draw(c, (7.75, 2.85), sandwich(lean=20), 0, 14, 0.64)
    draw(c, (11.65, 2.85), sandwich(), 14, 14, 0.62)
