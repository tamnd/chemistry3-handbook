"""I2, Chapter 13, Section 3: platinum. fig:wrk-current, fig:wrk-two-forms, fig:wrk-outside-inside, fig:wrk-shares, fig:wrk-clock, fig:wrk-bend,
fig:wrk-reach."""

import math
import random

from _i2 import STRUT, cross, hook, page
from _i2_04 import seen
from _i2_05 import glass
from _i2_10 import Frame, ten
from _i2_12 import DAY
from _i2_12_draw import times
from _i2_13 import AMMINES, GUANINES, INSIDE, K1, OPENING, OUTSIDE, RINGS, shares
from _i2_13_draw import ATOM, EDGE, SEA, SHORE, WATER_HUE, disc, panel, turned
from _i2_complex import square

from chb.figlib import FULL, figure, tint

CLOSED, OPEN, OH = "#15803D", "#0E7490", "#7C3AED"


def rod(c, x, y, long, hue="#4D7C0F", h=0.34):
    c.rounded_rect(x, y - h / 2, x + long, y + h / 2, h / 2 - 0.001, fill=tint(hue, 0.65), color=hue, width=1.1)


@figure("i2-13-story-of-a-current", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Two glasses with two wires each and bacteria below them in a circle. Left: the current is off, and there are twelve short rods, some of them in "
            "pairs. Right: the current is on, and there are three long threads.")
def current(c):
    page(c, FULL, 2.6)
    for x0, title, on in ((0.2, "current off: they divide", False), (6.9, "current on: they only grow", True)):
        c.text((x0 + 3.1, 6.25), STRUT + rf"\textbf{{{title}}}", gap=0)
        glass(c, x0 + 1.2, 2.0, "#DCEBF2", w=2.0, h=2.9, full=0.8)
        for d in (-0.4, 0.4):
            c.segment((x0 + 1.2 + d, 2.5), (x0 + 1.2 + d, 5.35), color=EDGE, width=2.4)
        c.rounded_rect(x0 + 0.6, 5.35, x0 + 1.8, 5.85, 0.08, fill="#FDE68A" if on else "white", color=EDGE, width=1.0)
        c.text((x0 + 1.2, 5.6), STRUT + ("on" if on else "off"), gap=0)
        mid = (x0 + 4.45, 3.7)
        c.circle((x0 + 1.2, 2.8), 0.2, color="ink", width=0.9)
        for up in (1, -1):
            c.segment((x0 + 1.2, 2.8 + 0.2 * up), (mid[0] - 0.5, mid[1] + 1.6 * up), color="mutedtext", width=0.7, dash="dashed")
        c.circle(mid, 1.72, fill="white", color=EDGE, width=1.2)
        if on:
            for y, a, long in ((4.35, -1.25, 2.5), (3.65, -1.55, 3.1), (2.95, -1.2, 2.45)):
                rod(c, mid[0] + a, y, long)
        else:
            for x, y in ((-1.2, 4.35), (-0.62, 4.35), (0.35, 4.55), (0.75, 4.05), (-1.5, 3.7), (-0.35, 3.75), (0.23, 3.75), (1.0, 3.5), (-1.25, 3.05),
                         (-0.45, 2.95), (0.13, 2.95), (-0.2, 2.35)):
                rod(c, mid[0] + x, y, 0.52)
    c.text((1.4, 1.55), STRUT + "platinum wires", gap=0, color="mutedtext")
    c.text((8.1, 1.55), STRUT + "platinum wires", gap=0, color="mutedtext")
    c.text((6.73, 0.6), STRUT + "What did it: the field, or something that came out of the wires?", gap=0)


@figure("i2-13-two-forms-of-platinum", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="Two flat squares with platinum in the middle. Left, cis: two chlorides on the right corners and two ammonia on the left. Right, trans: the chlorides "
            "stand at opposite corners. 232 pm to chlorine, 204 pm to nitrogen.")
def forms(c):
    page(c, FULL, 2.55)
    k = 1.75 / 232
    for x, name, seats, words in ((3.4, "cis", ("Cl", "Cl", "NH3", "NH3"), "the two chlorides side by side"),
                                  (10.0, "trans", ("Cl", "NH3", "Cl", "NH3"), "the two chlorides face to face")):
        at = [(x + (232 if s == "Cl" else 204) * k * math.cos(a), 3.4 + (232 if s == "Cl" else 204) * k * math.sin(a))
              for s, a in zip(seats, (math.radians(-45 + 90 * j) for j in range(4)))]
        c.polygon(at, fill="#EEF2F7", color=SHORE, width=0.8)
        for s, p in zip(seats, at):
            c.segment((x, 3.4), p, color="ink", width=1.5)
            hue = "#15803D" if s == "Cl" else "#1D4ED8"
            disc(c, p, "Cl" if s == "Cl" else "NH_3", 0.4, fill=tint(hue, 0.74), hue=hue)
        disc(c, (x, 3.4), "Pt", 0.42)
        c.text((x, 6.15), STRUT + rf"\textit{{{name}}}", gap=0)
        c.text((x, 0.95), STRUT + words, gap=0)
        if name == "cis":
            c.label((x + 0.45, 4.35), "232", pos="center", gap=0, size="footnotesize", tick=True, halo=True)
            c.label((x - 0.4, 4.3), "204", pos="center", gap=0, size="footnotesize", tick=True, halo=True)
    c.text((6.7, 0.4), STRUT + "lengths in pm; the squares are ideal, not measured", gap=0, color="mutedtext")


def crowd(rng, n, box, keep, gap):
    """n places in a box, away from each other and from the discs in keep (place, distance)."""
    out = []
    for _ in range(60000):
        if len(out) == n:
            return out
        p = (rng.uniform(box[0], box[2]), rng.uniform(box[1], box[3]))
        if all(math.dist(p, q) > gap for q in out) and all(math.dist(p, q) > d for q, d in keep):
            out.append(p)
    raise ValueError("no room for the dots")


def pt(c, x, y, chlorides, s=0.62):
    """cisplatin as a small square: two ammonia below, chlorides or water above."""
    for a, word in ((45, "Cl" if chlorides > 0 else "W"), (135, "Cl" if chlorides > 1 else "W"), (225, "N"), (315, "N")):
        p = (x + s * math.cos(math.radians(a)), y + s * math.sin(math.radians(a)))
        hue = {"Cl": "#15803D", "W": WATER_HUE, "N": "#1D4ED8"}[word]
        c.segment((x, y), p, color="ink", width=1.1)
        disc(c, p, word, 0.2, fill=tint(hue, 0.74) if word != "W" else "white", hue=hue, size="scriptsize")
    disc(c, (x, y), "Pt", 0.25, size="scriptsize")


@figure("i2-13-chloride-outside-and-inside", size=(FULL, 2.95), aspect="auto", kind="particles",
        alt="Two boxes of the same size. The left one, blood, holds 103 green dots of chloride, the right one, the cell, 4. In each a platinum complex: on the left "
            "with two chlorides, on the right with one chloride and one water. Below: open to closed, 0.05 and 1.3.")
def inside(c):
    page(c, FULL, 2.95)
    rng = random.Random(13)
    out, cell = K1 / OUTSIDE, K1 / INSIDE
    assert abs(out - 0.051) < 0.001 and abs(cell - 1.325) < 0.001 and round(cell / out) == 26
    for x0, title, n, chlorides, words in ((0.2, "blood", 103, 2, "0.05 open for one closed"), (7.0, "cell", 4, 1, "1.3 open for one closed")):
        c.rounded_rect(x0, 1.55, x0 + 6.2, 6.65, 0.15, fill=SEA, color="#BE123C" if n > 50 else EDGE, width=1.4)
        mid = (x0 + 3.1, 4.1)
        dots = crowd(rng, n, (x0 + 0.2, 1.75, x0 + 6.0, 6.45), ((mid, 1.05),), 0.37 if n > 50 else 1.4)
        assert len(dots) == n
        for p in dots:
            c.circle(p, 0.1, fill="#15803D", color="#15803D", width=0.5)
        pt(c, *mid, chlorides)
        c.text((x0 + 3.1, 7.05), STRUT + rf"\textbf{{{title}}}, {n} mmol/L", gap=0)
        c.text((x0 + 3.1, 1.1), STRUT + words, gap=0, color=CLOSED if n > 50 else OPEN)
    c.circle((3.4, 0.45), 0.1, fill="#15803D", color="#15803D", width=0.5)
    c.text((3.65, 0.45), STRUT + "chloride", pos="right", gap=0, color="mutedtext")
    disc(c, (5.9, 0.45), "W", 0.2, fill="white", hue=WATER_HUE, size="scriptsize")
    c.text((6.25, 0.45), STRUT + "water in the open place", pos="right", gap=0, color="mutedtext")


@figure("i2-13-shares-of-platinum", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Three curves against the chloride, from 1 mol/L on the left to 0.1 mmol/L on the right. The form with two chlorides falls from 98 per cent to near "
            "zero. The forms with water and with OH rise. At 103 mmol/L 85 per cent are closed, at 4 mmol/L 18 per cent.")
def share(c):
    page(c, FULL, 2.95)
    f = Frame(c, 1.5, 1.25, 13.0, 6.7, (0.0, 4.0), (0, 1))
    f.axes((0, 1, 2, 3, 4), (0, 0.25, 0.5, 0.75, 1), "chloride, mol/L", "share of the platinum",
           xl=[ten(-k) for k in range(5)], yl=[rf"{v}\,\%" for v in (0, 25, 50, 75, 100)])
    for j, hue in enumerate((CLOSED, OPEN, OH)):
        f.curve(lambda u, j=j: shares(10.0**-u)[j], color=hue, width=2.2)
    for place, word in ((OUTSIDE, "outside, 103"), (INSIDE, "inside, 4")):
        u = -math.log10(place)
        c.segment((f.x(u), f.low), (f.x(u), f.high), color="mutedtext", width=0.9, dash="dashed")
        c.text((f.x(u) + 0.12, f.y(0.96)), STRUT + word, pos="right", gap=0)
        for j, hue in enumerate((CLOSED, OPEN, OH)):
            c.circle(f.at(u, shares(place)[j]), 0.085, fill="white", color=hue, width=1.4)
    a, b = shares(OUTSIDE)[0], shares(INSIDE)[0]
    assert round(100 * a) == 85 and round(100 * b) == 18
    c.label((f.x(-math.log10(OUTSIDE)) + 0.15, f.y(a) + 0.12), r"85\,\%", pos="right", gap=0, color=CLOSED, halo=False)
    c.label((f.x(-math.log10(INSIDE)) + 0.15, f.y(b) + 0.2), r"18\,\%", pos="right", gap=0, color=CLOSED, halo=False)
    c.text((f.x(0.08), f.y(0.86)), STRUT + "two chlorides", pos="right", gap=0, color=CLOSED)
    c.text((f.x(3.98), f.y(0.76)), STRUT + "one water has lost an H⁺", pos="left", gap=0, color=OH)
    c.text((f.x(3.98), f.y(0.35)), STRUT + "one water", pos="left", gap=0, color=OPEN)


@figure("i2-13-clock-of-platinum", size=(FULL, 1.85), aspect="auto", kind="graph",
        alt="A line of times from a hundred thousandth of a second to a year. Water on nickel stays 31 microseconds. Half of the first chloride on platinum has gone "
            "after 12 hours. Between them lie nine powers of ten. A small mark shows a heartbeat.")
def clock(c):
    page(c, FULL, 1.85)
    half = math.log(2) / OPENING
    assert abs(half / 3600 - 11.9) < 0.05
    at = times(c, 0.6, 12.9, 1.35, -6, 8)
    nickel = 1 / 3.2e4
    for t, y, one, two, hue in ((nickel, 3.9, "water on nickel", "31 µs, the mean stay", "#0F6868"), (half, 3.9, "chloride on platinum", "12 hours for one half", "#BE123C")):
        c.segment((at(t), 1.35), (at(t), y - 0.5), color=hue, width=1.6)
        c.circle((at(t), 1.35), 0.12, fill=hue, color=hue, width=0.8)
        c.text((at(t), y + 0.15), STRUT + rf"\textbf{{{one}}}", gap=0, color=hue)
        c.text((at(t), y - 0.28), STRUT + two, gap=0, color=hue)
    c.circle((at(1.0), 1.35), 0.1, fill="white", color="ink", width=1.1)
    c.text((at(1.0), 1.85), STRUT + "a heartbeat", gap=0, color="mutedtext")
    c.arrow((at(nickel) + 0.2, 2.75), (at(half) - 0.2, 2.75), color="ink", width=1.0)
    c.arrow((at(half) - 0.2, 2.75), (at(nickel) + 0.2, 2.75), color="ink", width=1.0)
    powers = math.log10(half / nickel)
    assert 9.0 < powers < 9.3
    c.text(((at(nickel) + at(half)) / 2, 3.05), STRUT + "nine powers of ten", gap=0)


def lean():
    """The angle between the two flat bases of the crystal, in degrees."""
    import numpy as np

    n = []
    for g in GUANINES:
        p = np.array([g[k] for k in ("N1", "C2", "N3", "C4", "C5", "C6", "N7", "C8", "N9")], float)
        n.append(np.linalg.svd(p - p.mean(0))[2][2])
    return math.degrees(math.acos(min(1.0, abs(float(n[0] @ n[1])))))


def stair(c, o, scale, atoms, place, rings, tone=0.8):
    """Two bases seen from the side of the stair, from their places on the page."""
    for g, hue in ((0, "#0F6868"), (1, "#7C3AED")):
        for ring in rings:
            c.polygon([place(g, k) for k in ring], fill=tint(hue, tone), color=hue, width=1.5)
        for a, b in (("C6", "O6"), ("C2", "N2"), ("N9", "C1'")):
            c.segment(place(g, a), place(g, b), color=hue, width=1.3)


@figure("i2-13-platinum-bends-dna", size=(FULL, 2.9), aspect="auto", kind="molecule-3d",
        alt="Left: two flat bases one over the other, parallel, like two steps. Right: the two bases of the crystal, seen from the side. A platinum atom with two "
            "ammonia holds a nitrogen of each, and the bases open like a book, by about 30 degrees.")
def bend(c):
    page(c, FULL, 2.9)
    assert 25 < lean() < 35, lean()
    a, b = GUANINES
    mid = lambda g: tuple(sum(g[k][j] for k in ("N9", "C8", "N7", "C5", "C4", "C6", "N1", "C2", "N3")) / 9 for j in range(3))
    up = tuple(p - q for p, q in zip(mid(a), mid(b)))
    # look along the line in which the two planes meet, so that both bases are seen from their edges and a little of their faces
    import numpy as np

    n = []
    for g in (a, b):
        p = np.array([g[k] for k in ("N1", "C2", "N3", "C4", "C5", "C6", "N7", "C8", "N9")], float)
        v = np.linalg.svd(p - p.mean(0))[2][2]
        n.append(v if v @ np.array(up) > 0 else -v)
    along = np.cross(n[0], n[1])
    toward = along / np.linalg.norm(along)
    atoms = {f"{g}{k}": p for g, base in enumerate(GUANINES) for k, p in base.items()}
    atoms |= {"am0": AMMINES[0], "am1": AMMINES[1]}
    level = (n[0] + n[1]) / 2
    best = turned(atoms, tuple(level), tuple(toward + 0.0 * level))

    spot = {k: seen(p, 0, 17) for k, p in best.items()}
    k = 0.0062
    o = (10.7, 3.6)
    if spot["0N7"][0] < spot["0C2"][0]:
        o = (8.9, 3.6)
    at = lambda name: (o[0] + k * spot[name][0], o[1] + k * spot[name][1])
    c.text((3.0, 6.95), STRUT + r"\textbf{undisturbed: parallel}", gap=0)
    c.text((9.9, 6.95), STRUT + r"\textbf{with platinum: apart by 30°}", gap=0)
    c.segment((6.3, 0.9), (6.3, 6.6), color="light", width=1.0)
    # left: the lower base of the crystal, twice, the second one 340 pm above the first in the direction of its own normal
    flat = turned({q: tuple(s - t for s, t in zip(p, mid(b))) for q, p in b.items()}, tuple(n[1]), tuple(toward))
    side = {q: seen(p, 0, 17) for q, p in flat.items()}
    lift = seen((0, 0, 340), 0, 17)
    place = lambda g, q: (3.1 + k * (side[q][0] + (1 - g) * lift[0]), 2.6 + k * (side[q][1] + (1 - g) * lift[1]))
    stair(c, None, k, None, lambda g, q: place(g, q), RINGS)
    c.arrow((5.45, 2.65), (5.45, 2.65 + k * lift[1]), color="ink", width=0.9)
    c.arrow((5.45, 2.65 + k * lift[1]), (5.45, 2.65), color="ink", width=0.9)
    c.label((5.55, 2.65 + k * lift[1] / 2), "340", pos="right", gap=0, size="footnotesize", tick=True)
    stair(c, None, k, None, lambda g, q: at(f"{g}{q}"), RINGS)
    for name in ("0N7", "1N7", "am0", "am1"):
        c.segment(o, at(name), color="ink", width=1.6)
    for name in ("am0", "am1"):
        disc(c, at(name), "NH_3", 0.3, fill=tint(ATOM["N"], 0.75), hue=ATOM["N"], size="scriptsize")
    for name in ("0N7", "1N7"):
        disc(c, at(name), "N", 0.17, fill=tint(ATOM["N"], 0.6), hue=ATOM["N"], size="scriptsize")
    disc(c, o, "Pt", 0.34)
    c.text((3.0, 0.75), STRUT + "two steps, drawn", gap=0, color="mutedtext")
    c.text((9.9, 0.75), STRUT + "two guanines, measured", gap=0, color="mutedtext")
    c.text((6.73, 0.25), STRUT + "Only the flat bases are drawn, without the rest of the strand.", gap=0, color="mutedtext")


@figure("i2-13-trans-reaches-other-places", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Two squares with platinum. In the cis form the two free places are on neighbouring corners, 289 pm apart, and two neighbouring guanines on one strand "
            "fit. In the trans form they are on opposite corners, 409 pm apart, and the two guanines do not fit.")
def reach(c):
    page(c, FULL, 2.6)
    near, far = 204 * math.sqrt(2), 2 * 204.5
    assert abs(near - 289) < 1 and round(far) == 409
    k = 1.5 / 204
    for x, name, seats, gap, good in ((3.3, "cis", ("*", "*", "N", "N"), "289", True), (10.1, "trans", ("*", "N", "*", "N"), "409", False)):
        o = (x, 3.5)
        at = [(x + 204 * k * math.cos(a), 3.5 + 204 * k * math.sin(a)) for a in (math.radians(v) for v in ((45, 135, 225, 315) if good else (0, 90, 180, 270)))]
        free = [p for p, s in zip(at, seats) if s == "*"]
        for p, s in zip(at, seats):
            c.segment(o, p, color="ink", width=1.4, dash="solid" if s == "N" else "dashed")
            if s == "N":
                disc(c, p, "NH_3", 0.36, fill=tint("#1D4ED8", 0.74), hue="#1D4ED8")
            else:
                c.circle(p, 0.3, fill="white", color="#BE123C", width=1.4, dash="dashed")
        y = 5.35 if good else 2.95
        a, b = (sorted(free)[0][0], y), (sorted(free)[1][0], y)
        if good:
            c.arrow(((a[0] + b[0]) / 2, y), b, color="#BE123C", width=1.1)
            c.arrow(((a[0] + b[0]) / 2, y), a, color="#BE123C", width=1.1)
            c.text((x, y + 0.32), STRUT + gap + " pm", gap=0, color="#BE123C")
        else:
            y = 5.6
            a, b = (a[0], y), (b[0], y)
            for p in (a, b):
                c.segment(p, (p[0], 3.85), color="#BE123C", width=0.6, dash="dotted")
            c.arrow(((a[0] + b[0]) / 2, y), b, color="#BE123C", width=1.1)
            c.arrow(((a[0] + b[0]) / 2, y), a, color="#BE123C", width=1.1)
            c.text((x, y + 0.32), STRUT + gap + " pm", gap=0, color="#BE123C")
        disc(c, o, "Pt", 0.4)
        c.text((x - 2.6, 6.2), STRUT + rf"\textit{{{name}}}", gap=0)
        (hook if good else cross)(c, x - 2.45, 0.9, 0.18)
        c.text((x - 2.05, 1.1), STRUT + ("reaches two neighbours" if good else "cannot reach two neighbours"), pos="right", gap=0)
        c.text((x - 2.05, 0.65), STRUT + "on one strand", pos="right", gap=0)
