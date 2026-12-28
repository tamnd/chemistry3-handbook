"""P8, Chapter 6: the drawings."""

import itertools
import random

from _p8_gas import bet
from _p8_seats import (
    BACK,
    FULL,
    GREY,
    INK,
    OTHER,
    PRICE,
    PULL,
    PUSH,
    SEAT,
    SOLID,
    Plot,
    ball,
    card,
    figure,
    lines,
    math,
    np,
    page,
    tint,
    towers,
    way,
    words,
)


def heap(c, x, y, wide, high, seed=3):
    """A small heap of white powder."""
    rng = random.Random(seed)
    top = [(x - wide / 2 + wide * t, y + high * math.sin(math.pi * t) ** 1.3) for t in np.linspace(0, 1, 40)]
    c.polygon(top, fill="#F3F4F6", color=INK, width=1.0)
    for _ in range(26):
        t = rng.uniform(0.15, 0.85)
        c.circle((x - wide / 2 + wide * t, y + rng.uniform(0.1, 0.85) * high * math.sin(math.pi * t) ** 1.3), 0.03, color=None, fill=GREY)


@figure("p8-06-opening-spoon-and-house", size=(FULL, 3.6), aspect="auto", kind="story",
        alt="Left a small heap of white powder on a spoon, one gram. An arrow leads to a large square with sides of 14.7 metres, seen from above. In it stands the floor plan of a house and "
            "beside it a small person for the size.")
def opening(c):
    """P8, Chapter 6, fig:bet-opening."""
    page(c, FULL, 3.6)
    c.polygon([(0.5 + 1.3 + 1.3 * math.cos(t), 4.0 + 0.38 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)], fill="#E5E7EB", color=INK, width=1.2)
    c.polygon([(3.05, 4.08), (4.6, 4.5), (4.6, 4.3), (3.05, 3.9)], fill="#E5E7EB", color=INK, width=1.0)
    heap(c, 1.8, 4.0, 1.8, 0.75)
    words(c, 1.9, 5.4, "one gram of silica")
    way(c, (3.0, 2.8), (4.9, 2.8), color=PRICE, width=2.2)
    words(c, 2.6, 2.2, "all its walls, laid out flat", color=PRICE)
    x0, y0, s = 5.7, 1.0, 7.35
    c.polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], fill=tint(SEAT, 0.88), color=SEAT, width=1.6, layer=BACK)
    m = s / 14.7
    a, b, w, h = x0 + 1.6 * m, y0 + 2.2 * m, 11.5 * m, 9.0 * m
    c.polygon([(a, b), (a + w, b), (a + w, b + h), (a, b + h)], fill="white", color=INK, width=2.0)
    c.segment((a + 0.45 * w, b), (a + 0.45 * w, b + 0.62 * h), color=INK, width=1.5)
    c.segment((a, b + 0.62 * h), (a + 0.8 * w, b + 0.62 * h), color=INK, width=1.5)
    c.segment((a + 0.45 * w, b + 0.3 * h), (a + 0.85 * w, b + 0.3 * h), color=INK, width=1.5)
    words(c, a + 0.5 * w, b + 0.81 * h, "a house for a family,")
    words(c, a + 0.5 * w, b + 0.72 * h, "about 100 m²", color=INK)
    words(c, x0 + s / 2, y0 + s + 0.32, "217 m²: a square with sides of 14.7 m", color=SEAT)
    p = (x0 + 13.8 * m, y0 + 0.75 * m)
    c.circle((p[0], p[1] + 0.62), 0.12, color=INK, fill=INK)
    c.segment((p[0], p[1] + 0.5), (p[0], p[1] + 0.15), color=INK, width=2.0)
    c.segment((p[0], p[1] + 0.15), (p[0] - 0.12, p[1] - 0.2), color=INK, width=1.4)
    c.segment((p[0], p[1] + 0.15), (p[0] + 0.12, p[1] - 0.2), color=INK, width=1.4)
    c.segment((x0, 0.6), (x0 + 5 * m, 0.6), color=INK, width=1.6)
    words(c, x0 + 5 * m + 0.15, 0.6, "5 m", pos="right")


@figure("p8-06-three-views-layers", size=(FULL, 2.5), aspect="auto", kind="three-views",
        alt="Left: a heap of white powder in a glass tube. Middle: molecules in towers of different height on a solid. Right: a curve that climbs, bends and climbs again.")
def views(c):
    """P8, Chapter 6, fig:bet-three-views."""
    page(c, FULL, 2.5)
    tube = [(0.9, 5.6), (0.9, 1.7)] + [(2.0 + 1.1 * math.cos(t), 2.1 + 1.1 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 30)] + [(3.1, 1.7), (3.1, 5.6)]
    c.path(tube, color=INK, width=1.5)
    c.polygon([(2.0 + 1.0 * math.cos(t), 2.1 + 1.0 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 30)] + [(2.95, 2.3), (2.0, 2.6), (1.05, 2.3)], fill="#F3F4F6", color=GREY, width=0.8)
    words(c, 2.0, 0.4, "a white powder")
    towers(c, 4.4, 9.0, 2.1, [1, 2, 0, 3, 1, 0, 2, 1, 4], 0.23, depth=0.9)
    for x, y in ((4.9, 5.0), (6.9, 5.3)):
        ball(c, x, y, 0.23, sits=False)
    words(c, 6.7, 0.4, "layers on layers")
    f = Plot(c, (10.0, 1.5, 13.2, 5.2), (0, 0.85), (0, 5))
    f.axes(xticks=(), yticks=())
    f.curve(lambda u: bet(u, 1, 80), 0, 0.79, color=SEAT, width=1.9)
    f.show("the knee", (0.28, 2.6), 0.1, 1.0, pos="above")
    words(c, 11.6, 1.1, "relative pressure")
    words(c, 11.6, 0.4, "a curve that goes on")


@figure("p8-06-look-here-first", size=(FULL, 1.9), aspect="auto", kind="particles",
        alt="A row of seats. One molecule lands on a free seat and one lands on a molecule that already sits.")
def first(c):
    """P8, Chapter 6, fig:bet-look."""
    page(c, FULL, 1.9)
    s = towers(c, 0.4, 9.4, 1.2, [1, 0, 1, 1, 0, 1, 0, 1, 1], 0.32, depth=0.8)
    x = s[1][0]
    ball(c, x, 3.7, 0.32, sits=False)
    way(c, (x, 3.3), (x, 1.95), color=PRICE, width=1.9)
    words(c, x + 0.5, 3.8, "on the solid", pos="right", color=PRICE)
    x = s[5][0]
    ball(c, x, 3.9, 0.32, sits=False)
    way(c, (x, 3.5), (x, 2.35), color=SEAT, width=1.9)
    words(c, x + 0.5, 3.9, "on a molecule", pos="right", color=SEAT)
    lines(c, 9.9, 2.6, ["\\textbf{Look here first.}", "A molecule can be", "a seat for the next."])


@figure("p8-06-cold-tube", size=(FULL, 3.0), aspect="auto", kind="apparatus",
        alt="A flask of gas with a known pressure, a valve, a gauge and a glass tube with powder at its lower end. The end of the tube is in a bath of boiling nitrogen at 77 kelvin.")
def tube(c):
    """P8, Chapter 6, fig:bet-cold-tube."""
    page(c, FULL, 3.0)
    y = 6.0
    c.circle((1.9, 4.4), 1.0, color=INK, fill="#F8FAFC", width=1.5)
    for a, b in ((1.4, 4.6), (2.2, 4.9), (2.4, 4.1), (1.7, 3.9), (1.9, 4.4)):
        ball(c, a, b, 0.13, sits=False)
    c.segment((1.9, 5.4), (1.9, y), color=INK, width=1.5)
    c.segment((1.9, y), (9.0, y), color=INK, width=1.5)
    c.polygon([(3.7, y - 0.25), (4.3, y + 0.25), (4.3, y - 0.25), (3.7, y + 0.25)], fill="white", color=INK, width=1.3)
    words(c, 4.0, y + 0.65, "valve")
    c.circle((6.4, y + 0.0), 0.55, color=INK, fill="white", width=1.4)
    way(c, (6.4, y - 0.15), (6.7, y + 0.3), color=PUSH, width=1.3)
    words(c, 6.4, y + 0.95, "gauge for $p$")
    c.polygon([(7.5, 4.2), (7.7, 0.7), (10.3, 0.7), (10.5, 4.2)], fill="#E5E7EB", color=INK, width=1.4, layer=BACK)
    c.polygon([(7.75, 3.7), (7.9, 0.95), (10.1, 0.95), (10.25, 3.7)], fill=tint(PULL, 0.8), color=None, layer=BACK)
    c.path([(8.7, y), (8.7, 1.8)] + [(9.0 + 0.3 * math.cos(t), 1.8 + 0.3 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 20)] + [(9.3, 1.8), (9.3, y), (8.7, y)], color=INK, width=1.3, fill="white")
    c.polygon([(8.76, 2.3), (9.24, 2.3), (9.24, 1.8)] + [(9.0 + 0.24 * math.cos(t), 1.8 + 0.24 * math.sin(t)) for t in np.linspace(2 * math.pi, math.pi, 16)], fill="#9CA3AF", color=INK, width=0.8)
    c.segment((9.2, 2.1), (10.9, 2.1), color=GREY, width=0.7)
    words(c, 11.0, 2.1, "the powder", pos="right")
    c.segment((10.0, 3.2), (10.9, 3.2), color=GREY, width=0.7)
    lines(c, 11.0, 3.4, ["boiling nitrogen,", "77 K"], color=PULL)
    lines(c, 0.4, 2.7, ["a known amount", "of nitrogen gas"])
    lines(c, 3.6, 4.4, ["What is missing from", "the gas sits on", "the powder."])


@figure("p8-06-sum-in-four-lines", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Four cards in a row. Points give slope 0.429 and cut 0.022. One over their sum is 2.22 millimoles per gram. Times 97.6 this gives 217 square metres per gram. One plus slope over cut "
            "gives C, 20.8.")
def four_lines(c):
    """P8, Chapter 6, fig:bet-four-lines."""
    page(c, FULL, 2.4)
    data = ((0.2, 3.0, ("\\textbf{a line}", "slope 0.4288", "cut 0.0217"), PRICE), (5.0, 3.2, ("\\textbf{a layer}", "2.22 mmol/g"), SEAT), (10.0, 3.2, ("\\textbf{an area}", "217 m²/g"), PULL))
    for x, w, t, ink in data:
        card(c, x, 3.4, x + w, 5.5, color=ink, fill=tint(ink, 0.9))
        for k, s in enumerate(t):
            words(c, x + w / 2, (5.05 if len(t) == 3 else 4.8) - 0.6 * k, s)
    way(c, (3.3, 4.45), (4.9, 4.45))
    words(c, 4.1, 4.95, "$\\frac{1}{\\text{slope}+\\text{cut}}$")
    way(c, (8.3, 4.45), (9.9, 4.45))
    words(c, 9.1, 4.85, "$\\times\\ 97.6$")
    card(c, 5.0, 0.5, 8.2, 2.2, color=GREY, fill=tint(GREY, 0.9))
    words(c, 6.6, 1.7, "\\textbf{the hold}")
    words(c, 6.6, 1.05, "$C = 20.8$")
    way(c, (1.7, 3.3), (4.9, 1.35), color=GREY)
    words(c, 2.0, 1.75, "$1+\\frac{\\text{slope}}{\\text{cut}}$")
    lines(c, 8.7, 1.6, ["$C$ is not in the area. It tells", "how sharp the knee is."], color=GREY)


@figure("p8-06-size-of-one-nitrogen", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Balls lie side by side in a close layer, seen from above. Around one of them a six-sided tile is drawn, with an area of 0.162 square nanometres. The width of a ball is 0.43 nanometres.")
def tile(c):
    """P8, Chapter 6, fig:bet-one-tile."""
    page(c, FULL, 2.4)
    d = 1.2
    for row in range(4):
        for k in range(6):
            x, y = 1.1 + d * k + d / 2 * (row % 2), 1.0 + d * 0.866 * row
            c.circle((x, y), d / 2, color=INK, fill=tint(SEAT, 0.6), width=0.9)
    x, y = 1.1 + d * 2 + d / 2, 1.0 + d * 0.866
    r = d / math.sqrt(3)
    c.polygon([(x + r * math.cos(math.radians(30 + 60 * k)), y + r * math.sin(math.radians(30 + 60 * k))) for k in range(6)], fill=tint(PRICE, 0.55), color=PRICE, width=2.0)
    c.segment((x + 0.3, y), (8.9, y + 0.9), color=PRICE, width=0.8)
    lines(c, 9.0, y + 1.1, ["the tile of one molecule:", "0.162 nm²"], color=PRICE)
    u = 1.1 + d * 4
    yy = 1.0 + 2 * d * 0.866
    way(c, (u - d / 2, yy), (u + d / 2, yy), width=1.1)
    way(c, (u + d / 2, yy), (u - d / 2, yy), width=1.1)
    c.segment((u + 0.4, yy + 0.05), (8.9, yy + 1.0), color=GREY, width=0.7)
    words(c, 9.0, yy + 1.1, "0.43 nm wide", pos="right")
    lines(c, 9.0, 0.95, ["An agreement,", "not a measurement."], color=GREY)


def chain(c, items, y, high=1.7):
    x = 0.2
    for k, (t, w, ink) in enumerate(items):
        if ink is None:
            words(c, x + w / 2, y, t[0])
            if len(t) > 1:
                words(c, x + w / 2, y - 0.62, t[1], color=GREY)
        else:
            card(c, x, y - high / 2, x + w, y + high / 2, color=ink, fill=tint(ink, 0.9))
            for j, s in enumerate(t):
                words(c, x + w / 2, y + 0.3 - 0.6 * j, s)
        x += w


@figure("p8-06-molecules-to-metres", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="2.22 times ten to the minus three mole per gram, times 6.022 times ten to the 23 per mole, is 1.34 times ten to the 21 molecules. Times 0.162 times ten to the minus 18 square metres is "
            "217 square metres.")
def metres(c):
    """P8, Chapter 6, fig:bet-molecules-to-metres."""
    page(c, FULL, 2.2)
    chain(c, ((("$2.22\\times10^{-3}$", "mol in a gram"), 3.4, SEAT), (("$\\times\\ 6.022\\times10^{23}$", "per mole"), 3.2, None), (("$1.34\\times10^{21}$", "molecules"), 3.2, SEAT)), 4.3)
    chain(c, ((("$1.34\\times10^{21}$", "molecules"), 3.4, SEAT), (("$\\times\\ 0.162\\times10^{-18}$", "m² for each"), 3.2, None), (("217 m²", "in a gram"), 3.2, PULL)), 1.4)
    lines(c, 10.4, 4.6, ["count them:", "a hundred billion", "for each person", "on Earth"], color=GREY)
    lines(c, 10.4, 1.6, ["lay them out,", "one deep"], color=GREY)


@figure("p8-06-check-units", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Somebody multiplies 2.22 times ten to the minus three mole by 6.022 times ten to the 23 and by 0.162 and writes two times ten to the 20. A question mark stands at the end.")
def units(c):
    """P8, Chapter 6, fig:bet-check-units."""
    page(c, FULL, 1.6)
    card(c, 0.3, 1.4, 13.1, 3.3, color=GREY, fill="#FFFDF5")
    words(c, 6.7, 2.35, "$2.22\\times10^{-3}\\ \\times\\ 6.022\\times10^{23}\\ \\times\\ 0.162\\ =\\ 2\\times10^{20}$ m² in a gram ?")
    words(c, 6.7, 0.7, "The Earth has a surface of $5\\times10^{14}$ m².", color=PRICE)


@figure("p8-06-four-rules", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="A table with four rows: the rule, its reason, and a window that breaks it. Rule 1 is broken by the zeolite from 0.05 to 0.30, rule 2 by the carbon from 0.05 to 0.30, rule 3 by the silica from "
            "0.01 to 0.10, rule 4 by the carbon from 0.002 to 0.02.")
def rules(c):
    """P8, Chapter 6, fig:bet-four-rules."""
    page(c, FULL, 3.4)
    rows = (("1", ("$n(1-x)$ grows",), ("It is the share of the", "covered seats."), ("zeolite,", "0.05 to 0.30")), ("2", ("$C$ is positive",), ("It is a quotient of two", "positive constants."), ("carbon,", "0.05 to 0.30")),
            ("3", ("$n_\\mathrm{m}$ lies in", "the window"), ("You must have seen the", "place that you name."), ("silica,", "0.01 to 0.10")), ("4", ("curve and $C$ name", "the same pressure"), ("At $n_\\mathrm{m}$ the equation wants", "$x = 1/(1+\\sqrt{C})$."), ("carbon,", "0.002 to 0.02")))
    for x, s in ((0.95, "The rule"), (5.0, "Why"), (10.4, "A window that fails")):
        words(c, x, 8.2, "\\textbf{" + s + "}", pos="right")
    for k, (no, a, b, d) in enumerate(rows):
        y = 6.95 - 1.85 * k
        c.segment((0.2, y + 0.9), (13.3, y + 0.9), color=GREY, width=0.6)
        c.circle((0.5, y), 0.27, color=PRICE, fill=tint(PRICE, 0.8), width=1.1)
        words(c, 0.5, y, no)
        for x, t in ((0.95, a), (5.0, b), (10.4, d)):
            for j, s in enumerate(t):
                words(c, x, y + (0.26 if len(t) > 1 else 0) - 0.52 * j, s, pos="right", color=PUSH if x > 10 else INK)


@figure("p8-06-what-to-write-down", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="In the middle a card with 217 square metres per gram. Around it six cards: the gas nitrogen, the temperature 77 kelvin, the tile 0.162 square nanometres, the window 0.05 to 0.30, nine points, and C "
            "equal to 21.")
def companions(c):
    """P8, Chapter 6, fig:bet-write-down."""
    page(c, FULL, 2.5)
    card(c, 4.9, 2.4, 8.5, 4.0, color=PULL, fill=tint(PULL, 0.85), width=1.6)
    words(c, 6.7, 3.5, "BET area")
    words(c, 6.7, 2.9, "\\textbf{217 m²/g}")
    six = ((0.3, 4.6, "gas", "nitrogen"), (4.9, 4.6, "temperature", "77 K"), (9.5, 4.6, "tile", "0.162 nm²"), (0.3, 0.3, "window", "0.05 to 0.30"), (4.9, 0.3, "points", "9"), (9.5, 0.3, "$C$", "21"))
    for x, y, a, b in six:
        card(c, x, y, x + 3.6, y + 1.35, color=GREY, fill="#F9FAFB")
        words(c, x + 1.8, y + 0.95, a, color=GREY)
        words(c, x + 1.8, y + 0.4, b)
        c.segment((x + 1.8, y if y > 3 else y + 1.35), (6.7 + (x - 4.9) * 0.3, 4.0 if y > 3 else 2.4), color=GREY, width=0.8)


@figure("p8-06-hole-with-room-for-two", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Three gaps between grey walls. In the wide one there are a first and a second layer on the floor and room above. In the gap of 0.9 nanometres each wall has one layer and they touch. In the gap of "
            "0.5 nanometres one row of molecules touches both walls.")
def hole(c):
    """P8, Chapter 6, fig:bet-hole."""
    page(c, FULL, 2.7)
    r = 0.32
    nm = 2 * r / 0.43
    for k, (x, gap, t) in enumerate(((0.3, 2.6, ("a wide pore", "layer on layer")), (4.9, 0.9, ("0.9 nm", "no place for a second")), (9.5, 0.5, ("0.5 nm", "one touches two walls")))):
        y, h = 1.9, gap * nm
        for a, b in ((y - 0.55, y), (y + h, y + h + 0.55)):
            c.polygon([(x, a), (x + 3.7, a), (x + 3.7, b), (x, b)], fill=SOLID, color=None)
        c.segment((x, y), (x + 3.7, y), color=INK, width=1.1)
        c.segment((x, y + h), (x + 3.7, y + h), color=INK, width=1.1)
        for j in range(5):
            u = x + 0.45 + 0.7 * j
            if k == 2:
                ball(c, u, y + h / 2, r)
            else:
                ball(c, u, y + r + 0.02, r)
                if k == 1:
                    ball(c, u, y + h - r - 0.02, r)
                elif j in (0, 1, 3):
                    ball(c, u, y + 3 * r + 0.02, r)
        if k == 0:
            ball(c, x + 2.6, y + 2.9, r, sits=False)
        words(c, x + 1.85, 0.95, t[0])
        words(c, x + 1.85, 0.4, t[1], color=GREY)


def walk(points, step):
    """The ends of rulers of one length that are laid from point to point along a line."""
    here, marks = points[0], [points[0]]
    k = 0
    while k < len(points) - 1:
        a, b = points[k], points[k + 1]
        for t in np.linspace(0, 1, 41):
            m = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
            if math.dist(m, here) >= step - 1e-6:
                here = m
                marks.append(m)
        k += 1
    return marks


@figure("p8-06-rough-line-longer", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="The same rough line two times. Above, five long rulers cut across the bays. Below, 28 short rulers go into the bays, and laid in a row they are longer.")
def coast(c):
    """P8, Chapter 6, fig:bet-coast."""
    page(c, FULL, 2.5)
    rng = random.Random(301)
    y, amp = [0.0, 0.0], 0.75
    for _ in range(6):
        y = [v for a, b in itertools.pairwise(y) for v in (a, (a + b) / 2 + rng.uniform(-amp, amp))] + [0.0]
        amp *= 0.78
    line = list(zip(np.linspace(0.4, 10, len(y)), y, strict=True))
    last = walk(line, 1.8)[-1]
    line = [p for p in line if p[0] < last[0]] + [last]
    for base, step, ink, name in ((4.7, 1.8, PRICE, "a long ruler"), (1.5, 0.4, PULL, "a short ruler")):
        pts = [(u, base + v) for u, v in line]
        c.path(pts, color=GREY, width=1.0)
        marks = walk(pts, step)
        c.path(marks, color=ink, width=1.8)
        for m in marks:
            c.point(m, color=ink, r=1.6)
        words(c, 9.7, base + 0.35, name, pos="right", color=ink)
        words(c, 9.7, base - 0.2, f"{len(marks) - 1} times {step:.1f} = {(len(marks) - 1) * step:.1f} cm", pos="right")


@figure("p8-06-other-gases", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Three columns. Nitrogen is a molecule of two atoms on a charged wall and can stand or lie. Argon is a ball. Krypton is a larger ball, and few of them are in the gas above a small area.")
def gases(c):
    """P8, Chapter 6, fig:bet-other-gases."""
    page(c, FULL, 2.4)
    for k, (name, a, b) in enumerate((("nitrogen", "two ends: it can", "stand or lie"), ("argon", "one ball: no", "way to turn"), ("krypton", "little gas above:", "a small loss shows"))):
        x = 0.4 + 4.45 * k
        c.polygon([(x, 1.7), (x + 3.7, 1.7), (x + 3.7, 2.4), (x, 2.4)], fill=SOLID, color=INK, width=1.0)
        if k == 0:
            for q in (0.7, 1.9, 3.0):
                words(c, x + q, 2.05, "+")
            for (u, v), (s, t) in (((0.7, 2.68), (0.7, 3.12)), ((1.7, 2.68), (2.14, 2.68)), ((3.0, 2.68), (3.0, 3.12))):
                for m in ((x + u, v), (x + s, t)):
                    c.circle(m, 0.27, color=INK, fill=tint(PULL, 0.45), width=1.0)
        else:
            r = 0.3 if k == 1 else 0.36
            for q in (0.6, 1.4, 2.2, 3.0):
                c.circle((x + q, 2.42 + r), r, color=INK, fill=tint(OTHER if k == 2 else SEAT, 0.5), width=1.0)
        n = 7 if k < 2 else 1
        rng = random.Random(5 + k)
        for j in range(n):
            c.circle((x + 0.3 + 3.2 * (j + 0.5) / n, 4.25 + rng.uniform(-0.45, 0.35)), 0.16, color=GREY, fill="white", width=0.9)
        words(c, x + 1.85, 5.6, "\\textbf{" + name + "}")
        words(c, x + 1.85, 1.15, a)
        words(c, x + 1.85, 0.65, b)


@figure("p8-06-history-1938", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="A line of time. 1926: Emmett comes to the laboratory for ammonia. Then: two kinks in a curve, which were an error. Then: point B on their own curves. 1938: Brunauer, Emmett and Teller print the equation. "
            "2022: 61 laboratories fit it to the same points.")
def history(c):
    """P8, Chapter 6, fig:bet-history."""
    page(c, FULL, 2.5)
    c.segment((0.6, 3.6), (12.9, 3.6), color=GREY, width=1.6)
    five = (("1926", "Emmett comes to", "the ammonia", "laboratory"), ("then", "two kinks:", "an error with", "a good idea in it"), ("then", "point B: they", "choose a knee", "by eye"), ("1938", "Brunauer, Emmett", "and Teller print", "the equation"), ("2022", "61 laboratories", "fit it to the", "same points"))
    for k, (y, *t) in enumerate(five):
        x = 1.5 + 2.65 * k
        c.point((x, 3.6), color=PRICE if y != "then" else GREY, r=3.4)
        words(c, x, 4.15, "\\textbf{" + y + "}")
        for j, s in enumerate(t):
            words(c, x, 2.9 - 0.5 * j, s)
    words(c, 6.7, 5.5, "A wrong kink led to a right question.")
    words(c, 6.7, 0.8, "The distances on the line are not to scale.", color=GREY)


@figure("p8-06-error-true-area", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="A label of a bag of powder with the words area 1092 square metres per gram. A magnifying glass over the word area shows the small print: molecules of nitrogen that fit in, times 0.162.")
def label(c):
    """P8, Chapter 6, fig:bet-error-area."""
    page(c, FULL, 2.3)
    card(c, 0.4, 0.9, 5.4, 5.0, color=INK, fill="#F3F4F6", width=1.4)
    words(c, 2.9, 4.3, "\\textbf{Carbon}")
    words(c, 2.9, 3.0, "Area:")
    words(c, 2.9, 2.3, "\\textbf{1092 m²/g}")
    c.circle((9.4, 2.95), 2.35, color=INK, fill="white", width=2.4)
    c.segment((7.5, 1.55), (6.0, 0.55), color=INK, width=5.0)
    c.segment((3.5, 3.0), (7.05, 3.0), color=GREY, width=0.8, dash="dashed")
    for k, s in enumerate(("the nitrogen that", "went in below", "$x = 0.05$, counted,", "times 0.162 nm² for", "each molecule")):
        words(c, 9.4, 4.05 - 0.55 * k, s)


@figure("p8-06-problem-tablet", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Left, loose balls of a powder with gaps between them. Right, the same number of balls pressed together, so that they are flat where they touch.")
def tablet(c):
    """P8, Chapter 6, fig:bet-problem-tablet."""
    page(c, FULL, 2.2)
    rng = random.Random(2)
    for row in range(4):
        for k in range(6):
            c.circle((1.0 + 0.92 * k + 0.4 * (row % 2) + rng.uniform(-0.05, 0.05), 1.5 + 0.88 * row), 0.38, color=INK, fill="#E5E7EB", width=1.0)
    d = 0.76
    for row in range(4):
        for k in range(6):
            x, y = 8.2 + d * 0.96 * k + d * 0.48 * (row % 2), 1.6 + d * 0.84 * row
            r = d / math.sqrt(3) * 0.98
            c.polygon([(x + r * math.cos(math.radians(30 + 60 * q)), y + r * math.sin(math.radians(30 + 60 * q))) for q in range(6)], fill="#D1D5DB", color=INK, width=1.0)
    way(c, (6.6, 2.8), (7.6, 2.8), color=PRICE, width=2.0)
    words(c, 3.4, 0.55, "loose: 24 balls")
    words(c, 10.2, 0.55, "pressed: the same 24")


@figure("p8-06-summary-bet", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Four pictures in a row: a curve with a knee, towers of molecules, a straight line with a window, and a card with an area and the choices that made it.")
def summary(c):
    """P8, Chapter 6, fig:bet-summary."""
    page(c, FULL, 2.6)
    f = Plot(c, (0.5, 1.6, 3.1, 4.9), (0, 0.85), (0, 5))
    f.axes()
    f.curve(lambda u: bet(u, 1, 80), 0, 0.79, color=INK, width=1.6)
    f.dots([0.1], [1.0], r=3.0, color=PRICE)
    towers(c, 3.9, 6.6, 2.0, [1, 3, 0, 2, 1], 0.24, depth=0.5)
    g = Plot(c, (7.5, 1.6, 9.9, 4.9), (0, 0.5), (0, 0.3))
    g.axes()
    g.room(0.1, 0.32, SEAT, 0.85)
    g.curve(lambda u: 0.03 + 0.42 * u, 0, 0.5, color=PRICE, width=1.4)
    u = np.array([0.03, 0.13, 0.18, 0.23, 0.28, 0.39, 0.45])
    g.dots(u, 0.03 + 0.42 * u + np.array([-0.018, 0, 0, 0, 0, 0.025, 0.05]), r=2.0, color=INK)
    card(c, 10.5, 1.6, 13.3, 4.9, color=PULL, fill=tint(PULL, 0.9))
    for k, s in enumerate(("\\textbf{217 m²/g}", "nitrogen, 77 K", "0.05 to 0.30", "9 points", "$C$ = 21")):
        words(c, 11.9, 4.45 - 0.58 * k, s)
    for x, s in ((1.8, "a knee"), (5.25, "towers"), (8.7, "a window"), (11.9, "an honest number")):
        words(c, x, 0.9, s)
    for x in (3.35, 6.95, 10.15):
        way(c, (x, 0.9), (x + 0.45, 0.9), color=GREY)
