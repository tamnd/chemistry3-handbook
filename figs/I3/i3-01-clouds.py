"""I3, Chapter 1, Sections 4 and 5 and a problem: the clouds of two rings and of iron, the ladder, the count and the neighbours. fig:snd-five-clouds,
fig:snd-ten-clouds, fig:snd-which-fits, fig:snd-step, fig:snd-ladder, fig:snd-count, fig:snd-one-more, fig:snd-longer, fig:snd-problem-ruthenium."""

import math

from _i3 import (
    BETWEEN,
    EDGE,
    FLOOR,
    GIFT,
    METAL,
    SHORE,
    SOFT,
    STAR,
    bold,
    ce,
    flight,
    gift,
    own,
    page,
    panel,
    say,
    sheet,
    span,
)
from _i3_01 import FAR, HIGH, WIDE, five, oval, ring_cloud, shade, share, signed
from _i3_cloud import NAME, PART
from chb.figlib import FULL, figure, tint

ANGLE = math.atan2(WIDE, HIGH)                                          # between the axis and the way to a carbon atom


def signs(c, x, y):
    for k, (sign, word) in enumerate(((1, "plus"), (-1, "minus"))):
        c.circle((x + 1.7 * k, y), 0.13, **shade(sign))
        say(c, x + 0.25 + 1.7 * k, y, word, pos="right", size="small")


@figure("i3-01-ring-of-five-clouds", size=(FULL, 3.3), aspect="auto", kind="orbital",
        alt="Five rings from above at three heights. Lowest, one ring with five equal signs. Higher, two rings that one plane cuts. Highest, two rings that two "
            "planes cut. The size of a spot is the share of the corner.")
def five_clouds(c):
    page(c, FULL, 3.3)
    rows = ((("0",), 2.0, "no plane"), (("1c", "1s"), 2 * math.cos(math.radians(72)), "one plane"), (("2c", "2s"), 2 * math.cos(math.radians(144)), "two planes"))
    c.arrow((0.75, 0.5), (0.75, 8.0), color="ink", width=0.9)
    say(c, 0.95, 7.95, "energy", pos="right", size="small", color="mutedtext")
    for kinds, e, words in rows:
        y = 1.05 + (2.0 - e) * 1.63
        flight(c, 2.6, y, len(kinds), FLOOR if e > 0 else STAR, w=0.95, gap=0.25)
        for j, kind in enumerate(kinds):
            o = (5.7 + 2.5 * j, y)
            r = 0.68
            pts = five(o, r)
            m = int(kind[0])
            for i in range(m):                                          # the planes stand where the wave of the ring is zero
                b = math.pi * (i + (0.5 if kind[1] == "c" else 0.0)) / m
                d = (1.35 * r * math.sin(b), 1.35 * r * math.cos(b))
                c.segment((o[0] - d[0], o[1] - d[1]), (o[0] + d[0], o[1] + d[1]), color=EDGE, width=1.1, dash="dashed")
            c.path(pts, color=SHORE, width=1.2, closed=True)
            for k, p in enumerate(pts):
                a = share(kind, k)
                if abs(a) > 0.02:
                    c.circle(p, 0.42 * math.sqrt(abs(a)), **shade(a))
        say(c, 10.0, y + 0.2, words, pos="right")
        say(c, 10.0, y - 0.28, "room for 2 electrons" if len(kinds) == 1 else "room for 4 electrons", pos="right", size="small", color="mutedtext")
    signs(c, 9.9, 7.95)


ROWS = (("0", "no plane"), ("1c", "one plane"), ("1s", "one plane"), ("2c", "two planes"), ("2s", "two planes"))


@figure("i3-01-five-pairs-of-ring-clouds", size=(FULL, 3.55), aspect="auto", kind="orbital",
        alt="Two rows of five pictures. Each has two rings from the side with upright clouds. In the upper row the inner sides of the two rings have the same sign, in "
            "the lower row opposite signs.")
def ten_clouds(c):
    page(c, FULL, 3.55)
    for j, (words, face) in enumerate((("same inner signs", 1), ("opposite inner signs", -1))):
        y = 6.55 - 4.4 * j
        say(c, 0.2, y + 2.0, bold(words), pos="right")
        for k, (kind, name) in enumerate(ROWS):
            x = 1.4 + 2.66 * k
            ring_cloud(c, (x, y + 0.72), kind, r=0.8, s=0.62, face=-1)
            ring_cloud(c, (x, y - 0.72), kind, r=0.8, s=0.62, face=face)
            c.circle((x, y), 0.06, fill="ink", color="ink", width=0.5)
            say(c, x, y - 1.8, name, size="small", color="mutedtext")
    signs(c, 9.9, 8.55)


FITS = (("no plane, same", 1, ("s", "z2")), ("no plane, opposite", 1, ("z",)), ("one plane, same", 2, ("x", "y")), ("one plane, opposite", 2, ("xz", "yz")),
        ("two planes, same", 2, ("x2-y2", "xy")), ("two planes, opposite", 2, ()))
ORDER = ("s", "x", "y", "z", "z2", "x2-y2", "xy", "xz", "yz")


@figure("i3-01-which-fits-which", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A table. No plane, same signs: s and d z squared. No plane, opposite: p z. One plane, same: p x and p y. One plane, opposite: d xz and d yz. Two planes, "
            "same: d x squared minus y squared and d xy. Two planes, opposite: nobody.")
def fits(c):
    page(c, FULL, 2.6)
    x = lambda k: 5.35 + 0.96 * k
    say(c, 0.25, 6.15, "two rings, inner signs", pos="right", color="mutedtext")
    for k, name in enumerate(ORDER):
        c.label((x(k), 6.15), NAME[name], pos="center", gap=0)
    for i, (words, n, friends) in enumerate(FITS):
        y = 5.35 - 0.9 * i
        if i % 2 == 0:
            c.rounded_rect(0.1, y - 0.45, 13.36, y + 0.45, 0.06, color=None, fill=SOFT)
        say(c, 0.25, y, words, pos="right")
        say(c, 4.5, y, rf"{n}$\times$", size="small", color="mutedtext")
        for k, name in enumerate(ORDER):
            if name in friends:
                c.circle((x(k), y), 0.17, fill=GIFT, color=GIFT, width=1.0)
            else:
                c.circle((x(k), y), 0.035, fill=SHORE, color=SHORE, width=0.5)
    c.segment((0.1, 5.8), (13.36, 5.8), color=EDGE, width=0.9)
    assert sorted(f for _, _, w in FITS for f in w) == sorted(ORDER) and sum(n for _, n, _ in FITS) == 10


@figure("i3-01-step-through-the-overlap", size=(FULL, 2.35), aspect="auto", kind="orbital",
        alt="The five d clouds of iron, each between two rings. Under each the number at a carbon atom: xz and yz 0.83, z squared 0.47, x squared minus y squared and "
            "xy 0.31.")
def step(c):
    page(c, FULL, 2.35)
    k = 1.05
    for i, name in enumerate(("xz", "yz", "z2", "x2-y2", "xy")):
        o = (1.35 + 2.69 * i, 3.6)
        for up in (1, -1):
            c.path(oval((o[0], o[1] + 0.8 * k * HIGH * up), 0.8 * k * WIDE, 0.26 * k), color=EDGE, width=1.6, closed=True)
        signed(c, o, name, 1.12, turn=24, tilt=14)
        c.label((o[0], 1.45), NAME[name], pos="center", gap=0)
        z, r = math.cos(ANGLE), math.sin(ANGLE)
        top = {"xz": math.sqrt(3) * r * z, "yz": math.sqrt(3) * r * z, "z2": PART["z2"](r, 0, z)}.get(name, math.sqrt(3) / 2 * r * r)
        say(c, o[0], 0.85, bold(f"{top:.2f}"))
    say(c, 0.2, 0.3, "the number: how strongly the cloud points at a carbon atom", pos="right", size="small", color="mutedtext")
    signs(c, 10.2, 0.3)
    assert abs(math.hypot(HIGH, WIDE) - FAR) < 1e-9


@figure("i3-01-ladder-of-ferrocene", size=(FULL, 2.75), aspect="auto", kind="orbital",
        alt="A ladder of eleven levels. Six low ones with a pair each, mostly on the rings. Three with a pair each, mostly on iron. A gap. Two with a star, empty.")
def ladder(c):
    page(c, FULL, 2.75)
    x = 4.6
    c.arrow((0.7, 0.4), (0.7, 6.6), color="ink", width=0.9)
    say(c, 0.9, 6.5, "energy", pos="right", size="small", color="mutedtext")
    for y, n in ((0.65, 1), (1.25, 1), (1.85, 2), (2.45, 2)):
        flight(c, x, y, n, FLOOR, ("ud",) * n, w=0.85, gap=0.2)
    flight(c, x, 3.75, 3, BETWEEN, ("ud",) * 3, w=0.85, gap=0.2)
    flight(c, x, 5.75, 2, STAR, ("", ""), w=0.85, gap=0.2)
    c.brace((6.35, 2.85), (6.35, 0.55))
    say(c, 6.9, 1.85, bold("mostly on the rings"), pos="right")
    say(c, 6.9, 1.4, "six levels, 12 electrons", pos="right", size="small", color="mutedtext")
    say(c, 6.9, 4.1, bold("mostly on iron"), pos="right")
    c.label((9.65, 4.1), r"\mathrm{d}_{x^2-y^2},\ \mathrm{d}_{xy},\ \mathrm{d}_{z^2}", pos="right", gap=0, color=BETWEEN)
    say(c, 6.9, 3.65, "three levels, 6 electrons", pos="right", size="small", color="mutedtext")
    say(c, 6.9, 6.0, bold("with a star"), pos="right")
    c.label((9.65, 6.0), r"\mathrm{d}_{xz}^{*},\ \mathrm{d}_{yz}^{*}", pos="right", gap=0, color=STAR)
    say(c, 6.9, 5.55, "two levels, empty", pos="right", size="small", color="mutedtext")
    span(c, 2.45, 3.75, 5.75, "gap", side="left")


@figure("i3-01-count-of-ferrocene", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Two sheets. With neutral pieces: iron 8, ring 5, ring 5, total 18. With ions: iron two plus 6, ring minus 6, ring minus 6, total 18. Under each the dots.")
def count(c):
    page(c, FULL, 2.2)
    sheet(c, 0.4, 5.4, "with neutral pieces", (("iron, group 8", "8"), ("ring, " + ce("C5H5"), "5"), ("ring, " + ce("C5H5"), "5")), w=5.7, h=0.66, total="18")
    sheet(c, 7.3, 5.4, "with ions", ((ce("Fe^2+"), "6"), ("ring, " + ce("C5H5^-"), "6"), ("ring, " + ce("C5H5^-"), "6")), w=5.7, h=0.66, total="18")
    for x, numbers in ((0.55, (8, 5, 5)), (7.45, (6, 6, 6))):
        at = own(c, x, 1.25, numbers[0], step=0.2, pair=0.07) + 0.52
        for n in numbers[1:]:
            at = gift(c, at, 1.25, n, step=0.2, pair=0.07) + 0.52
    own(c, 0.55, 0.45, 1)
    say(c, 0.8, 0.45, "electron of iron", pos="right", size="small")
    gift(c, 4.2, 0.45, 1)
    say(c, 4.45, 0.45, "electron of a ring", pos="right", size="small")


@figure("i3-01-one-more-two-more", size=(FULL, 2.3), aspect="auto", kind="orbital",
        alt="Three ladders with nine full levels as a block and two levels with a star. Iron: both empty, moment 0.00. Cobalt: one electron, moment 1.73. Nickel: two "
            "electrons in two levels, moment 2.89.")
def one_more(c):
    page(c, FULL, 2.3)
    for i, (name, n, held, moment) in enumerate((("iron", 18, ("", ""), "0.00"), ("cobalt", 19, ("u", ""), "1.73"), ("nickel", 20, ("u", "u"), "2.89"))):
        x = 2.27 + 4.46 * i
        panel(c, x - 2.17, 0.1, x + 2.17, 5.7, name)
        flight(c, x, 3.95, 2, STAR, held, w=0.95, gap=0.3, side=0.75)
        c.rounded_rect(x - 1.4, 1.95, x + 1.4, 2.95, 0.08, color=FLOOR, width=1.1, fill=tint(FLOOR, 0.85))
        say(c, x, 2.62, "nine full levels")
        say(c, x, 2.22, "18 electrons", size="small", color="mutedtext")
        say(c, x, 1.4, f"together {n}")
        say(c, x, 0.65, bold(f"moment {moment}"))


@figure("i3-01-longer-by-each-electron", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Distance from metal to carbon against the count. 15 for vanadium 226.9 picometres, 18 for iron 206.4, 19 for cobalt about 210, 20 for nickel 217.3 with a "
            "spread from 212.5 to 218.6.")
def longer(c):
    page(c, FULL, 2.85)
    x = lambda n: 2.6 + (n - 15) * 1.95
    y = lambda d: 1.35 + (d - 200) * 0.17
    c.arrow((1.6, y(200)), (1.6, 7.0), color="ink", width=0.9)
    c.arrow((1.6, y(200)), (13.1, y(200)), color="ink", width=0.9)
    for d in range(200, 231, 10):
        c.segment((1.5, y(d)), (1.6, y(d)), color="ink", width=0.9)
        say(c, 1.4, y(d), str(d), pos="left", size="small")
        if d > 200:
            c.segment((1.6, y(d)), (13.0, y(d)), color="light", width=0.7)
    for n in range(15, 21):
        c.segment((x(n), y(200)), (x(n), y(200) - 0.1), color="ink", width=0.9)
        say(c, x(n), y(200) - 0.38, str(n), size="small")
    say(c, 7.3, 0.3, "electrons counted at the metal", size="small", color="mutedtext")
    say(c, 1.8, 6.95, "metal to carbon, pm", pos="right", size="small", color="mutedtext")
    c.segment((x(18), y(200)), (x(18), 6.1), color=GIFT, width=1.0, dash="dashed")
    for n, d, a, b, word, note, full in ((15, 226.9, 226.0, 227.8, "vanadium", "cold crystal", True), (18, 206.4, None, None, "iron", "gas", True),
                                         (19, 210, None, None, "cobalt", "about", False), (20, 217.3, 212.5, 218.6, "nickel", "warm crystal", True)):
        if a:
            c.segment((x(n), y(a)), (x(n), y(b)), color=METAL, width=1.2)
            for e in (a, b):
                c.segment((x(n) - 0.1, y(e)), (x(n) + 0.1, y(e)), color=METAL, width=1.2)
        c.circle((x(n), y(d)), 0.13, fill=METAL if full else "white", color=METAL, width=1.4)
        say(c, x(n) + 0.28, y(d) + 0.16, f"{word}, {d}" if full else f"{word}, about {d}", pos="right", size="small")
        if full:
            say(c, x(n) + 0.28, y(d) - 0.26, note, pos="right", size="small", color="mutedtext")


@figure("i3-01-problem-ruthenium-sandwich", size=(FULL, 2.1), aspect="auto", kind="orbital",
        alt="Eleven empty levels: six at the bottom, three above them, then a gap and two with a star.")
def ruthenium(c):
    page(c, FULL, 2.1)
    x = 6.0
    for y, n in ((0.5, 1), (0.95, 1), (1.4, 2), (1.85, 2)):
        flight(c, x, y, n, FLOOR, w=0.95, gap=0.25)
    flight(c, x, 2.85, 3, BETWEEN, w=0.95, gap=0.25)
    flight(c, x, 4.65, 2, STAR, w=0.95, gap=0.25)
    span(c, 3.6, 2.85, 4.65, "gap", side="left")
    say(c, 8.3, 4.65, "two levels with a star", pos="right")
    say(c, 8.3, 2.85, "three, mostly on the metal", pos="right")
    say(c, 8.3, 1.2, "six, mostly on the rings", pos="right")
