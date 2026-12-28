"""I3, Chapter 11: bars, curves and lines. fig:cbn-opening, fig:cbn-counts, fig:cbn-slide, fig:cbn-clock, fig:cbn-disorder, fig:cbn-one-goes, fig:cbn-check-metal,
fig:cbn-crowd, fig:cbn-answer-promoter. The curves are computed from the equations of the chapter. The barriers are those of the thesis of 1997, in _i3_11."""

import math

from _i3 import GIFT, METAL, OTHER, PHOSPHINE, SHORE, page, panel, say
from _i3_07 import graph, rate
from _i3_11 import BARRIERS, CARBONYL, HOT, IODINE, METHYL, RHODIUM, RT_ROOM, height
from chb.figlib import FULL, figure, tint


def line(c, X, Y, f, a, b, hue, n=120, width=2.2, dash="solid"):
    c.path([(X(u), Y(f(u))) for u in (a + (b - a) * k / n for k in range(n + 1))], color=hue, width=width, dash=dash)


def dot(c, x, y, hue, r=0.1, fill=None):
    c.circle((x, y), r, fill=fill or hue, color=hue, width=1.6)


FOUR = (("methanol", 1, METHYL), ("carbon monoxide", 1, CARBONYL), ("rhodium", 2, METAL), ("iodomethane", 2, IODINE))


@figure("i3-11-opening-four-doublings", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Four bars for the speed of a reactor when one partner is doubled. Twice the methanol gives speed 1, twice the carbon monoxide 1, twice the rhodium 2, twice the iodomethane 2. The speed at "
            "the start was 1.")
def opening(c):
    page(c, FULL, 2.5)
    X, Y = lambda k: 2.55 + 2.95 * k, lambda v: 1.15 + 2.0 * v
    for v in (0, 1, 2):
        c.segment((1.0, Y(v)), (13.1, Y(v)), color="ink" if v == 0 else "light", width=0.9)
        say(c, 0.86, Y(v), str(v), pos="left")
    say(c, 0.2, Y(2) + 0.62, "speed", pos="right")
    for k, (name, v, hue) in enumerate(FOUR):
        c.polygon([(X(k) - 0.7, Y(0)), (X(k) + 0.7, Y(0)), (X(k) + 0.7, Y(v)), (X(k) - 0.7, Y(v))], fill=tint(hue, 0.6), color=hue, width=1.4)
        say(c, X(k), Y(0) - 0.36, "twice the")
        say(c, X(k), Y(0) - 0.84, name, color=hue)
    c.segment((1.0, Y(1)), (13.1, Y(1)), color=OTHER, width=1.2, dash="dashed")
    say(c, X(0) + 0.05, Y(1) + 0.3, "at the start", color=OTHER)


@figure("i3-11-counts-round-rhodium", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two lines over five stations. The count goes 16, 18, 16, 18, 16. The oxidation number goes 1, 3, 3, 3, 1.")
def counts(c):
    page(c, FULL, 2.6)
    row = (*RHODIUM, RHODIUM[0])
    ox = [{"I": 1, "III": 3}[s[2]] for s in row]
    X = lambda k: 3.35 + 2.2 * k
    N, Q = lambda n: 4.55 + 0.62 * (n - 16), lambda q: 1.75 + 0.55 * (q - 1)
    for n in (16, 18):
        c.segment((X(0) - 0.5, N(n)), (X(4) + 0.6, N(n)), color="light", width=0.6)
        say(c, 2.65, N(n), str(n), pos="left")
    for q, name in ((1, "I"), (3, "III")):
        c.segment((X(0) - 0.5, Q(q)), (X(4) + 0.6, Q(q)), color="light", width=0.6)
        say(c, 2.65, Q(q), name, pos="left")
    say(c, 0.1, N(17), "count", pos="right", color=GIFT)
    say(c, 0.1, Q(2), "rhodium", pos="right", color=OTHER)
    c.path([(X(k), N(s[1])) for k, s in enumerate(row)], color=GIFT, width=2.0)
    c.path([(X(k), Q(q)) for k, q in enumerate(ox)], color=OTHER, width=2.0)
    names = (("the square", ""), ("with methyl", ""), ("with acetyl,", "one place empty"), ("with acetyl,", "full"), ("the square", "again"))
    for k, s in enumerate(row):
        dot(c, X(k), N(s[1]), GIFT)
        dot(c, X(k), Q(ox[k]), OTHER, fill="white")
        say(c, X(k), 0.95, names[k][0], size="small")
        if names[k][1]:
            say(c, X(k), 0.52, names[k][1], size="small")


SCARCE = 0.01                                                            # where the model of the sliders lets a partner of order zero get scarce


def enough(x):
    """1 at the start, nearly 1 with more, and 0 when nothing is left."""
    return (1 + SCARCE) * x / (SCARCE + x)


@figure("i3-11-turn-up-the-iodomethane", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Four sliders from 0 to 3 and one bar for the speed. Rhodium stands at 1, iodomethane at 2, methanol at 1 and carbon monoxide at 1. The speed is 2.")
def sliders(c):
    page(c, FULL, 2.45)
    now = (("rhodium", 1, METAL), ("iodomethane", 2, IODINE), ("methanol", 1, METHYL), ("carbon monoxide", 1, CARBONYL))
    speed = now[0][1] * now[1][1] * enough(now[2][1]) * enough(now[3][1])
    assert abs(speed - 2) < 1e-12 and enough(0) == 0 and enough(2) < 1.0051
    X = lambda v: 3.9 + 1.55 * v
    for k, (name, v, hue) in enumerate(now):
        y = 5.0 - 1.15 * k
        say(c, 0.2, y, name, pos="right", color=hue)
        c.segment((X(0), y), (X(3), y), color=SHORE, width=3.0)
        c.segment((X(0), y), (X(v), y), color=hue, width=3.0)
        c.segment((X(1), y - 0.2), (X(1), y + 0.2), color="ink", width=0.9)
        c.circle((X(v), y), 0.2, fill=tint(hue, 0.7), color=hue, width=1.6)
    for v in (0, 1, 2, 3):
        say(c, X(v), 0.85, str(v), color="mutedtext")
    say(c, X(1.5), 0.36, "times the amount at the start", color="mutedtext")
    Y = lambda v: 1.55 + 0.42 * v
    c.rounded_rect(11.0, Y(0), 12.2, Y(9), 0.04, color=SHORE, width=0.9, fill="white")
    c.rounded_rect(11.0, Y(0), 12.2, Y(speed), 0.04, color=GIFT, width=1.4, fill=tint(GIFT, 0.6))
    for v in (0, 3, 6, 9):
        say(c, 10.85, Y(v), str(v), pos="left")
    say(c, 11.6, Y(0) - 0.7, "speed 2", color=GIFT)


CLOCK = ((2, "step, in methanol", METHYL, "solid"), (0, "whole, first group", GIFT, "dashed"), (1, "whole, second group", GIFT, "dotted"), (3, "step, in dichloromethane", PHOSPHINE, "solid"),
         (4, "step, in iodomethane", IODINE, "solid"))


@figure("i3-11-speed-from-a-barrier", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="The computed waiting time of one rhodium against the temperature from 25 to 185 degrees Celsius, on a ladder of factors of ten. Five lines fall from between 3 and 11 hours at 25 degrees to "
            "between 1 and 22 seconds at 185 degrees.")
def clock(c):
    page(c, FULL, 3.1)
    x0, x1, y0 = 1.75, 8.2, 1.35
    X, Y = lambda t: x0 + (t - 25) / 160 * (x1 - x0), lambda s: y0 + 1.12 * math.log10(s)
    for s, name in ((1, "1 s"), (10, "10 s"), (60, "1 min"), (600, "10 min"), (3600, "1 h"), (36000, "10 h")):
        c.segment((x0, Y(s)), (x1, Y(s)), color="light", width=0.6)
        say(c, x0 - 0.14, Y(s), name, pos="left")
    c.segment((x0, y0), (x1, y0), color="ink", width=1.0)
    c.segment((x0, y0), (x0, Y(50000)), color="ink", width=1.0)
    for t in (25, 65, 105, 145, 185):
        c.segment((X(t), y0), (X(t), y0 - 0.09), color="ink", width=0.9)
        say(c, X(t), y0 - 0.34, str(t))
    say(c, (x0 + x1) / 2, y0 - 0.88, "temperature in °C")
    say(c, 0.1, Y(50000) + 0.42, "mean waiting time, computed", pos="right")
    ends = []
    for (k, name, hue, dash), y in zip(CLOCK, (1.35, 2.0, 2.65, 3.3, 3.95), strict=True):
        _, dh, ds = BARRIERS[k]
        wait = lambda t, dh=dh, ds=ds: 1 / rate(dh, ds, t + 273.15)
        ends.append(wait(185))
        line(c, X, Y, wait, 25, 185, hue, width=2.0, dash=dash)
        c.segment((X(185) + 0.06, Y(ends[-1])), (8.85, y), color=hue, width=0.8)
        say(c, 8.95, y, name, pos="right", color=hue)
    assert [round(v, 1) for v in ends] == [1.3, 2.1, 3.5, 7.9, 21.8], ends
    say(c, 8.95, 5.25, "with 1 mol/L", pos="right", color="mutedtext")
    say(c, 8.95, 4.75, "of iodomethane:", pos="right", color="mutedtext")


@figure("i3-11-lost-disorder", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Five bars, each of two parts, computed at 185 degrees Celsius in kJ per mol. Heat and lost disorder: first group 64 and 53, second group 57 and 62, in methanol 60 and 55, in dichloromethane "
            "53 and 69, in iodomethane 50 and 76.")
def disorder(c):
    page(c, FULL, 2.55)
    X = lambda e: 4.15 + 0.064 * e
    for e in (0, 50, 100):
        c.segment((X(e), 0.75), (X(e), 5.3), color="ink" if e == 0 else "light", width=0.9)
        say(c, X(e), 0.42, str(e))
    say(c, 13.36, 0.42, "kJ/mol", pos="left")
    names = ("the whole, first group", "the whole, second group", "step, in methanol", "step, in dichloromethane", "step, in iodomethane")
    for k, (name, (_, dh, ds)) in enumerate(zip(names, BARRIERS, strict=True)):
        y = 4.9 - 0.88 * k
        lost = height(dh, ds, HOT) - dh
        for a, b, hue in ((0, dh, GIFT), (dh, dh + lost, OTHER)):
            c.polygon([(X(a), y - 0.29), (X(b), y - 0.29), (X(b), y + 0.29), (X(a), y + 0.29)], fill=tint(hue, 0.65), color=hue, width=1.1)
            say(c, X((a + b) / 2), y, f"{b - a:.0f}")
        say(c, 0.1, y, name, pos="right")
        say(c, X(dh + lost) + 0.12, y, f"{dh + lost:.0f}", pos="right", color="mutedtext")
    say(c, X(28), 5.95, "heat", color=GIFT)
    say(c, X(90), 5.95, "lost disorder", color=OTHER)


@figure("i3-11-one-goes-one-comes", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Computed amounts against time in hours at 25 degrees Celsius. The square falls from 100 percent, the acetyl complex rises, and the two cross at 50 percent after 4.1 hours. The methyl complex "
            "stays below 1 percent and lies on the axis.")
def one_goes(c):
    page(c, FULL, 2.6)
    k = rate(53, -150, 298.15) * 3600
    half = math.log(2) / k
    assert abs(half - 4.1) < 0.05
    X, Y = graph(c, (1.45, 1.35, 9.6, 5.75), (0, 16), (0, 100), (0, 4, 8, 12, 16), (0, 50, 100), "time in hours", r"share of the rhodium in \%, computed")
    line(c, X, Y, lambda t: 100 * math.exp(-k * t), 0, 16, METAL)
    line(c, X, Y, lambda t: 100 * 0.99 * (1 - math.exp(-k * t)), 0, 16, METHYL)
    line(c, X, Y, lambda t: math.exp(-k * t), 0, 16, OTHER, width=2.6)
    c.segment((X(half), Y(0)), (X(half), Y(50)), color=SHORE, width=1.0, dash="dashed")
    say(c, X(half) + 0.12, Y(13), "4.1 h", pos="right")
    say(c, 9.8, Y(93), "acetyl complex comes", pos="right", color=METHYL, size="small")
    say(c, 9.8, Y(12), "the square goes", pos="right", color=METAL, size="small")
    say(c, 9.8, Y(0), "methyl: too low to see", pos="right", color=OTHER, size="small")


SEVEN = 700                                                              # how much faster the neutral complex is


def two_ways(x):
    """The speed of all the metal when the neutral complex and the ion stand as x to 1."""
    return (1 + SEVEN * x) / (1 + x)


@figure("i3-11-check-which-metal", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two graphs of the computed speed against carbon monoxide and against iodide, both from 1 to 4 times the start. In reactor P both lines stay at 1. In reactor Q the speed rises to 3.5 with "
            "carbon monoxide and falls to 0.35 with iodide.")
def which(c):
    page(c, FULL, 2.6)
    start = two_ways(0.01)
    up, down = lambda n: two_ways(0.01 * n) / start, lambda n: two_ways(0.01 / n) / start
    assert abs(up(2) - 1.856) < 0.001 and abs(up(4) - 3.52) < 0.01 and abs(down(4) - 0.346) < 0.001
    for x, name in ((0.1, "reactor P"), (6.88, "reactor Q")):
        panel(c, x, 0.1, x + 6.48, 6.5, name)
        X, Y = graph(c, (x + 0.85, 1.35, x + 6.0, 4.9), (1, 4), (0, 4), (1, 2, 3, 4), (0, 1, 2, 3, 4), "times the amount at the start", "speed, computed")
        if name[-1] == "Q":
            line(c, X, Y, up, 1, 4, CARBONYL)
            line(c, X, Y, down, 1, 4, IODINE)
            say(c, X(2.05), Y(3.45), "more carbon monoxide", color=CARBONYL, size="small")
            say(c, X(3.0), Y(0.82), "more iodide", color=IODINE, size="small")
        else:
            c.segment((X(1), Y(1.04)), (X(4), Y(1.04)), color=CARBONYL, width=2.2)
            c.segment((X(1), Y(0.96)), (X(4), Y(0.96)), color=IODINE, width=2.2)
            say(c, X(2.5), Y(1.45), "more carbon monoxide", color=CARBONYL, size="small")
            say(c, X(2.5), Y(0.55), "more iodide", color=IODINE, size="small")


RATIOS = ((1.8, "1.8", 0.25, -0.12), (4.2, "4.2", 0.25, -0.12), (10, "10", 0.18, -0.28), (24, "24, with propene", -0.05, -0.38), (60, "60, two phosphorus atoms", -1.7, 0.36))


@figure("i3-11-crowd-makes-it-straight", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The share of the straight aldehyde in percent against the difference of two passes in kJ per mol, computed for 25 degrees Celsius. Points: ratio 1.8 at 1.5 and 64 percent, 4.2 at 3.6 and 81 "
            "percent, 10 at 5.7 and 91 percent, 24 at 7.9 and 96 percent, 60 at 10.1 and 98.4 percent.")
def crowd(c):
    page(c, FULL, 2.7)
    X, Y = graph(c, (1.45, 1.35, 13.1, 5.8), (0, 13), (50, 100), (0, 2, 4, 6, 8, 10, 12), (50, 60, 70, 80, 90, 100), "difference of the two passes in kJ/mol",
                 r"straight aldehyde in \%, computed")
    line(c, X, Y, lambda d: 100 / (1 + math.exp(-d / RT_ROOM)), 0, 13, GIFT)
    for r, words, dx, dy in RATIOS:
        d, s = RT_ROOM * math.log(r), 100 * r / (1 + r)
        assert abs(100 / (1 + math.exp(-d / RT_ROOM)) - s) < 1e-9
        dot(c, X(d), Y(s), OTHER)
        say(c, X(d) + dx, Y(s) + dy, words, pos="right", color=OTHER)
    say(c, 13.0, Y(62), "the numbers at the points:", pos="left", color="mutedtext")
    say(c, 13.0, Y(56), "straight for one branched", pos="left", color="mutedtext")


@figure("i3-11-answer-promoter", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="The computed gain in speed against the amount of the helper Z from 0 to 1. With iridium it rises from 1 over 1.25 at 0.25 and 1.64 at 0.5 to 3.28 at 1. With rhodium it stays at 1.")
def promoter(c):
    page(c, FULL, 2.5)
    free = lambda z: (9 - 10 * z + math.sqrt((9 - 10 * z) ** 2 + 40)) / 20
    gain = lambda z: two_ways(0.01 / free(z)) / two_ways(0.01)
    X, Y = graph(c, (1.45, 1.35, 10.6, 5.3), (0, 1), (0, 4), (0, 0.25, 0.5, 0.75, 1), (0, 1, 2, 3, 4), "amount of the helper Z", "speed, computed")
    line(c, X, Y, gain, 0, 1, PHOSPHINE)
    line(c, X, Y, lambda z: 1, 0, 1, METAL)
    for z, v in ((0.25, 1.25), (0.5, 1.64), (1, 3.28)):
        assert abs(gain(z) - v) < 0.005, gain(z)
        dot(c, X(z), Y(gain(z)), PHOSPHINE)
        say(c, X(z) - 0.15, Y(v) + 0.32, f"{v}", pos="left", color=PHOSPHINE)
    say(c, 10.85, Y(3.28), "iridium", pos="right", color=PHOSPHINE)
    say(c, 10.85, Y(1), "rhodium", pos="right", color=METAL)
