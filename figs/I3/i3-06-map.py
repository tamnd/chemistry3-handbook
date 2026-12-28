"""I3, Chapter 6, Section 4: a map with two axes. fig:tol-map, fig:tol-walk, fig:tol-crowd, fig:tol-corners, fig:tol-check-corner, the summary and
the problems with the map."""

import math

from _i3 import (
    CHLORINE,
    EDGE,
    EMPTY,
    GIFT,
    OTHER,
    PHOSPHINE,
    SHORE,
    SOFT,
    bold,
    cross,
    page,
    panel,
    say,
)
from _i3_phosphines import CONE, TEP, name, share, table
from chb.figlib import FULL, figure, tint

COLOURS = "real"
LEFT, LOW, WIDE, TALL = 1.75, 1.15, 11.3, 6.0
A0, A1, V0, V1 = 80, 200, 2050, 2120


def X(a):
    return LEFT + (a - A0) * WIDE / (A1 - A0)


def Y(v):
    return LOW + (v - V0) * TALL / (V1 - V0)


def chart(c, words=True):
    """The axes of the map: the cone angle to the right, the parameter upward."""
    c.arrow((X(A0), Y(V0)), (X(A1) + 0.25, Y(V0)), color="ink", width=1.0)
    c.arrow((X(A0), Y(V0)), (X(A0), Y(V1) + 0.2), color="ink", width=1.0)
    for a in range(A0, A1 + 1, 20):
        c.segment((X(a), Y(V0)), (X(a), Y(V1)), color="light", width=0.5)
        say(c, X(a), Y(V0) - 0.3, f"{a}°", size="footnotesize")
    for v in range(V0, V1 + 1, 10):
        c.segment((X(A0), Y(v)), (X(A1), Y(v)), color="light", width=0.5)
        say(c, X(A0) - 0.12, Y(v), str(v), pos="left", size="footnotesize")
    if words:
        say(c, X(A1) + 0.2, 0.35, r"cone angle $\theta$: takes more room \,$\rightarrow$", pos="left")
        say(c, 0.1, Y(V1) + 0.5, r"parameter in cm$^{-1}$", pos="right")
        say(c, 0.1, 0.35, r"low number: rich metal", pos="right", color=GIFT)


PLACE = {"PH3": (0.18, 0.0, "right"), "PF3": (0.18, 0.0, "right"), "P(OMe)3": (0.18, 0.0, "right"), "PMe3": (-0.18, 0.0, "left"), "PCl3": (0.18, 0.0, "right"),
         "PHPh2": (0.18, 0.0, "right"), "P(OPh)3": (0.18, 0.0, "right"), "PEt3": (0.0, -0.36, "center"), "P(CF3)3": (0.18, 0.0, "right"),
         "PPh3": (0.0, 0.36, "center"), "PiPr3": (-0.18, -0.05, "left"), "PBn3": (0.0, 0.36, "center"), "PCy3": (-0.05, -0.36, "center"),
         "PtBu3": (0.18, -0.1, "right"), "P(C6F5)3": (-0.18, 0.0, "left"), "P(o-Tol)3": (-0.1, 0.38, "center")}


def spots(c, which=PLACE, hue=PHOSPHINE, names=True):
    for p in which:
        c.circle((X(CONE[p]), Y(TEP[p])), 0.1, fill=hue, color="white", width=0.7)
        if names:
            dx, dy, side = PLACE[p]
            say(c, X(CONE[p]) + dx, Y(TEP[p]) + dy, name(p), pos=side)


@figure("i3-06-map-of-phosphines", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="A map of sixteen phosphines. To the right the cone angle from 80 to 200 degrees, upward the parameter from 2050 to 2120. The points are spread over the whole field and lie "
            "on no line. Trimethylphosphine is small and gives much, tri-tert-butylphosphine is large and gives much, phosphorus trifluoride is small and gives little.")
def whole(c):
    page(c, FULL, 3.2)
    chart(c)
    spots(c)


def ball(c, o, r, n, half, words, sub, hue=PHOSPHINE):
    """A metal with n flat caps round it: a cut through the sphere, where each cone takes its share of the circle by the share of the sphere."""
    c.circle(o, r, fill=SOFT, color=SHORE, width=1.0)
    part, at = 360 * half, 90 + 180 * half
    for _ in range(n):
        pts = [o] + [(o[0] + r * math.cos(math.radians(at - part * k / 30)), o[1] + r * math.sin(math.radians(at - part * k / 30))) for k in range(31)]
        c.polygon(pts, fill=tint(hue, 0.65), color=hue, width=1.0, opacity=0.75)
        at -= part
    c.circle(o, 0.24, fill="#CBD5E1", color=EDGE, width=1.0)
    c.label(o, r"\mathrm{M}", pos="center", gap=0, size="scriptsize", tick=True)
    say(c, o[0], o[1] - r - 0.36, words)
    say(c, o[0], o[1] - r - 0.8, sub, color=OTHER if n * half > 1 else "mutedtext", size="footnotesize")


@figure("i3-06-walk-on-the-map", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="One metal with one, two and three of the same phosphine, for two phosphines. With trimethylphosphine the parts of the sphere are 24, 48 and 73 percent. With "
            "tri-tert-butylphosphine they are 51, 102 and 153 percent, and the third is crossed out.")
def walk(c):
    page(c, FULL, 2.3)
    for x0, p in ((0.1, "PMe3"), (6.8, "PtBu3")):
        panel(c, x0, 0.1, x0 + 6.5, 5.75, "")
        say(c, x0 + 3.25, 5.35, name(p) + rf",\ \ {CONE[p]:.0f}°,\ \ {TEP[p]:.0f} cm$^{{-1}}$")
        for n in (1, 2, 3):
            s = share(CONE[p])
            o = (x0 + 1.15 + 2.1 * (n - 1), 3.0)
            ball(c, o, 0.95, n, s, f"{n}", f"{100 * n * s:.0f} \\%")
            if n * s > 1.1:
                cross(c, o[0], o[1], 0.8, width=2.2)


@figure("i3-06-crowd-lets-go", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Three bars for one platinum atom. It holds four trimethylphosphines, three triphenylphosphines or two tri-tert-butylphosphines. Each bar is cut into the parts of the "
            "single cones, 24, 35 and 51 percent, and all three bars end close to 100 percent.")
def crowd(c):
    page(c, FULL, 2.4)
    x0, w = 3.6, 7.6
    for k, r in enumerate(table("holds.csv")):
        p, n = r["phosphine"], int(r["held"])
        y, s = 4.35 - 1.3 * k, share(CONE[p])
        say(c, 0.2, y + 0.2, f"{n} of " + name(p), pos="right")
        say(c, 0.2, y - 0.25, f"{CONE[p]:.0f}° each", pos="right", size="footnotesize", color="mutedtext")
        for j in range(n):
            a, b = x0 + w * s * j, x0 + w * s * (j + 1)
            c.polygon([(a, y - 0.38), (b, y - 0.38), (b, y + 0.38), (a, y + 0.38)], fill=tint(PHOSPHINE, 0.65), color=PHOSPHINE, width=1.1)
            say(c, (a + b) / 2, y, f"{100 * s:.0f} \\%")
        say(c, x0 + 1.12 * w, y, bold(f"{n * s:.2f}"), pos="right")
    c.segment((x0 + w, 0.85), (x0 + w, 5.05), color=GIFT, width=1.4, dash="dashed")
    say(c, x0 + w, 5.4, "one whole sphere", color=GIFT)
    say(c, 6.7, 0.35, "how many of them platinum keeps, and the part of the sphere that their cones cover")


@figure("i3-06-four-corners-of-the-map", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A square with four fields. Small and rich, trimethylphosphine: many fit, the metal gives much. Large and rich, tri-tert-butylphosphine: few fit, there is an empty place. "
            "Small and poor, phosphorus trifluoride: it is like carbon monoxide. Large and poor, with fluorinated rings: room, and a metal that holds little.")
def corners(c):
    page(c, FULL, 2.7)
    for x0, y0, title, p, hue, lines in (
            (1.0, 3.35, "small, poor metal", "PF3", OTHER, ("stands in for CO:", "gives a little, takes a lot;", "all places can be filled")),
            (7.25, 3.35, "large, poor metal", "P(C6F5)3", OTHER, ("keeps others away, and the", "metal lets other neighbours", "go easily")),
            (1.0, 0.2, "small, rich metal", "PMe3", GIFT, ("many fit: the metal is full", "and gives easily;", "hardly an empty place")),
            (7.25, 0.2, "large, rich metal", "PtBu3", GIFT, ("two are the most: an empty", "place is left, and the", "metal can give"))):
        c.rounded_rect(x0, y0, x0 + 6.05, y0 + 3.0, 0.12, color=hue, width=1.0, fill=tint(hue, 0.94))
        say(c, x0 + 0.25, y0 + 2.6, bold(title), pos="right", color=hue)
        say(c, x0 + 5.8, y0 + 2.6, name(p), pos="left")
        for k, w in enumerate(lines):
            say(c, x0 + 0.25, y0 + 1.85 - 0.5 * k, w, pos="right")
    c.arrow((0.6, 5.9), (0.6, 0.8), color=GIFT, width=1.6)
    c.text((0.28, 3.3), r"\rotatebox{90}{\strut the pair gives more}", pos="center", gap=0, color=GIFT)


@figure("i3-06-check-pick-a-corner", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The map without names. Four points A, B, C and D: A at 107 degrees and 2080, B at 118 and 2064, C at 182 and 2056, D at 184 and 2091.")
def corner(c):
    page(c, FULL, 2.7)
    global TALL
    keep, TALL = TALL, 4.8
    chart(c)
    spots(c, ("P(OMe)3", "PMe3", "PtBu3", "P(C6F5)3"), names=False)
    for w, p in (("A", "P(OMe)3"), ("B", "PMe3"), ("C", "PtBu3"), ("D", "P(C6F5)3")):
        say(c, X(CONE[p]) + 0.2, Y(TEP[p]) + 0.25, bold(w), pos="right")
    TALL = keep


@figure("i3-06-problem-place-a-new-one", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The map with some known phosphines. A dashed level line at 2062.7 marks the band of a new phosphine, and a question mark stands on it.")
def new_one(c):
    page(c, FULL, 2.7)
    global TALL
    keep, TALL = TALL, 4.8
    chart(c)
    c.circle((X(118), Y(2064.1)), 0.1, fill=PHOSPHINE, color="white", width=0.7)
    spots(c, ("PEt3", "PPh3", "PiPr3", "PtBu3", "P(o-Tol)3", "PF3"))
    say(c, X(118), Y(2064.1) + 0.33, name("PMe3"))
    c.segment((X(A0), Y(2062.7)), (X(A1), Y(2062.7)), color=EMPTY, width=1.6, dash="dashed")
    say(c, X(A0) + 0.15, Y(2062.7) - 0.28, "new: 2062.7", pos="right", color=EMPTY)
    TALL = keep


@figure("i3-06-problem-read-the-map", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="A part of the map with six points and their names: trimethyl, triethyl, triphenyl, triisopropyl, tricyclohexyl and tri-tert-butylphosphine.")
def read(c):
    page(c, FULL, 2.4)
    x, y = lambda a: 1.75 + (a - 110) * 11.0 / 80, lambda v: 1.1 + (v - 2054) * 4.3 / 16
    c.arrow((x(110), y(2054)), (x(192), y(2054)), color="ink", width=1.0)
    c.arrow((x(110), y(2054)), (x(110), y(2071)), color="ink", width=1.0)
    for a in range(110, 191, 10):
        c.segment((x(a), y(2054)), (x(a), y(2070)), color="light", width=0.5)
        say(c, x(a), y(2054) - 0.3, f"{a}°", size="footnotesize")
    for v in range(2054, 2071, 4):
        c.segment((x(110), y(v)), (x(190), y(v)), color="light", width=0.5)
        say(c, x(110) - 0.12, y(v), str(v), pos="left", size="footnotesize")
    for p in ("PMe3", "PEt3", "PPh3", "PiPr3", "PCy3", "PtBu3"):
        c.circle((x(CONE[p]), y(TEP[p])), 0.1, fill=PHOSPHINE, color=PHOSPHINE)
        say(c, x(CONE[p]) + 0.05, y(TEP[p]) + 0.38, name(p))
    say(c, 13.2, 0.35, r"cone angle $\theta$", pos="left")
    say(c, 0.1, 0.35, r"parameter in cm$^{-1}$", pos="right")


@figure("i3-06-summary-two-scales", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A table with three rows: the electronic parameter, the cone angle and the bite angle. For each it says what is read, what it does, and what it cannot tell.")
def summary(c):
    page(c, FULL, 2.5)
    cols = (0.25, 3.35, 6.95, 10.2)
    for x, w in zip(cols, ("the number", "how you get it", "what it does", "what it does not tell"), strict=True):
        say(c, x, 5.95, bold(w), pos="right")
    rows = ((GIFT, "parameter", "2056 to 2115", ("the high band of three", "CO on nickel"), ("sets how rich", "the metal is"), ("giving and taking", "one by one")),
            (PHOSPHINE, "cone angle", "87° to 194°", ("a cone from the metal,", "228 pm from P"), ("sets how many fit,", "and who must go"), ("that rings can turn", "and mesh")),
            (CHLORINE, "bite angle", "74° to 149°", ("P, metal, P in a", "crystal"), ("helps one shape,", "hinders another"), ("the ligand's part and", "the metal's part")))
    for k, (hue, w, r, *cells) in enumerate(rows):
        y = 4.85 - 1.8 * k
        c.rounded_rect(0.08, y - 0.8, 13.35, y + 0.8, 0.1, color=hue, width=1.0, fill=tint(hue, 0.94))
        say(c, cols[0], y + 0.25, bold(w), pos="right", color=hue)
        say(c, cols[0], y - 0.27, r, pos="right")
        for x, (a, b) in zip(cols[1:], cells, strict=True):
            say(c, x, y + 0.25, a, pos="right")
            say(c, x, y - 0.27, b, pos="right")


