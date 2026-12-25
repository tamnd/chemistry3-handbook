"""B1, Chapter 14, Section 4 and two problems: a jar and a tub, the narrow place, the brake of isoleucine, and what a brake does to the level."""

import math

from _b1 import PROTEIN, blob, page, tint
from _b1_14 import FAT, GREY, HOT, RING, SUGAR, WET, Frame, bar, rest, rows, run, say
from chb.figlib import FULL, figure

COLOURS = "real"
BLUE = "#0E7490"
ORCHID = "#86198F"


def flow(first, second):
    """J of the two steps with s = 1; second stands for K times e2."""
    return 1 / (1 / first + 1 / second)


assert [round(flow(*p), 2) for p in ((1, 9), (2, 9), (1, 18), (2, 18))] == [0.9, 1.64, 0.95, 1.8]


@figure("b1-14-flow-not-balance", size=(FULL, 2.65), kind="apparatus",
        alt="Left: a closed jar with a lid, half full of water. Nothing goes in and nothing goes out. Right: a tub with an open tap above it and an open drain below it. Water runs in and out, and "
            "the level stands at the same height as in the jar.")
def tub(c):
    page(c, FULL, 2.65)
    level = 3.6
    say(c, 3.0, 6.35, "at balance", "mutedtext")
    say(c, 9.8, 6.35, "a steady flow", "mutedtext")
    c.segment((6.1, 0.4), (6.1, 6.1), color="light", width=0.8)
    c.polygon([(1.65, 1.5), (4.35, 1.5), (4.35, level), (1.65, level)], fill=WET, color=None)
    c.segment((1.65, level), (4.35, level), color=BLUE, width=1.2)
    c.path([(1.65, 5.0), (1.65, 1.5), (4.35, 1.5), (4.35, 5.0)], color="ink", width=1.6)
    bar(c, 1.5, 5.0, 3.0, 0.35, "ink", tint(GREY, 0.6), 1.2)
    rows(c, 3.0, 0.85, ["nothing in, nothing out"])
    # the tub
    x0, x1 = 7.6, 11.9
    c.polygon([(x0, 1.9), (x1, 1.9), (x1, level), (x0, level)], fill=WET, color=None)
    c.segment((x0, level), (x1, level), color=BLUE, width=1.2)
    c.path([(x0, 4.3), (x0, 1.9), (9.55, 1.9), (9.55, 1.35)], color="ink", width=1.6)
    c.path([(x1, 4.3), (x1, 1.9), (9.95, 1.9), (9.95, 1.35)], color="ink", width=1.6)
    bar(c, 9.6, 0.75, 0.3, 1.2, None, tint(BLUE, 0.65))
    c.path([(6.9, 5.55), (8.35, 5.55), (8.35, 5.05)], color="ink", width=1.4)
    c.path([(6.9, 5.2), (8.0, 5.2), (8.0, 5.05)], color="ink", width=1.4)
    c.segment((7.3, 5.55), (7.3, 5.85), color="ink", width=1.4)
    c.segment((7.0, 5.85), (7.6, 5.85), color="ink", width=2.2)
    bar(c, 8.05, level, 0.25, 5.05 - level, None, tint(BLUE, 0.65))
    c.arrow((8.65, 4.95), (8.65, 4.1), color=BLUE, width=1.6)
    say(c, 8.85, 4.6, "in", BLUE, "right")
    c.arrow((10.25, 1.55), (10.25, 0.7), color=BLUE, width=1.6)
    say(c, 10.45, 1.15, "out, as much as in", BLUE, "right")
    say(c, x1 + 0.12, level, "the level", "mutedtext", "right")


@figure("b1-14-narrow-place", size=(0.95 * FULL, 2.85), kind="graph",
        alt="The flow against the amount of one enzyme, from 0 to 5 times. The curve for the first enzyme rises steeply at the start, through 0.9 at 1 and 1.64 at 2, and becomes flatter. The curve for the "
            "second enzyme rises at once to 0.9 at 1 and stays nearly level under 1.")
def narrow(c):
    page(c, 0.95 * FULL, 2.85)
    at = Frame(c, (1.2, 1.35, 9.6, 6.4), (0, 5), (0, 4), range(6), range(5), "amount of the enzyme, 1 is the start", "flow $J$")
    xs = [0.02 + 0.02 * k for k in range(250)]
    at.path(c, [(0, 0)] + [(x, flow(x, 9)) for x in xs], SUGAR, 2.2)
    at.path(c, [(0, 0)] + [(x, flow(1, 9 * x)) for x in xs], BLUE, 2.2)
    for x, y in ((1, 0.9), (2, flow(2, 9))):
        c.point(at(x, y), color="ink" if x == 1 else SUGAR, r=2.8)
    c.point(at(2, flow(1, 18)), color=BLUE, r=2.8)
    say(c, *(at(2, flow(2, 9)) + (-0.1, 0.3)), "1.64", SUGAR, "left")
    say(c, *(at(2, flow(1, 18)) + (0.0, -0.3)), "0.95", BLUE)
    say(c, *(at(1, 0.9) + (-0.05, 0.32)), "0.90", "ink", "left")
    say(c, *(at(5, flow(5, 9)) + (0.15, 0)), "more of the first", SUGAR, "right")
    say(c, *(at(5, flow(1, 45)) + (0.15, 0)), "more of the second", BLUE, "right")


@figure("b1-14-brake-loop", size=(FULL, 2.6), kind="mechanism",
        alt="A row of six stations: threonine, four without names, and isoleucine, with five arrows. The first arrow has a large enzyme with a pocket for threonine and a second place beside it. A red line "
            "goes back from isoleucine to this second place.")
def loop(c):
    page(c, FULL, 2.6)
    y = 3.0
    xs = [1.0, 5.6, 7.15, 8.7, 10.25, 12.3]
    for k, x in enumerate(xs[:-1]):
        a, b = x + (0.38 if k else 0.45), xs[k + 1] - (0.45 if k == 4 else 0.38)
        c.arrow((a, y), (b, y), color=RING, width=2.2)
    blob(c, 3.3, y + 0.35, 1.2, seed=9, colour=PROTEIN, k=0.78, rough=0.05)
    c.arrow((1.45, y), (5.2, y), color=RING, width=2.2)
    # the two places on the enzyme
    c.circle((2.85, y), 0.33, fill="white", color=PROTEIN, width=1.2)
    c.polygon([(2.85 + 0.24 * math.cos(math.radians(a)), y + 0.24 * math.sin(math.radians(a))) for a in (90, 210, 330)], fill=tint(SUGAR, 0.4), color=SUGAR, width=1.1)
    bar(c, 3.72, y + 0.72, 0.44, 0.44, HOT, tint(HOT, 0.5), 1.4)
    for k, x in enumerate(xs):
        if k == 0:
            c.polygon([(x + 0.32 * math.cos(math.radians(a)), y + 0.32 * math.sin(math.radians(a))) for a in (90, 210, 330)], fill=tint(SUGAR, 0.4), color=SUGAR, width=1.3)
        elif k == 5:
            bar(c, x - 0.25, y - 0.25, 0.5, 0.5, HOT, tint(HOT, 0.5), 1.4)
        else:
            c.circle((x, y), 0.24, fill="white", color=RING, width=1.8)
    say(c, xs[0], y - 0.75, "threonine")
    say(c, xs[5] - 0.1, y - 0.75, "isoleucine")
    c.path([(12.3, y + 0.4), (12.3, 5.4), (3.94, 5.4), (3.94, y + 1.75)], color=HOT, width=1.8)
    c.arrow((3.94, y + 1.8), (3.94, y + 1.22), color=HOT, width=1.8)
    say(c, 8.1, 5.75, "slows the first enzyme", HOT)
    rows(c, 3.3, 1.2, ["the first enzyme,", "with two places"], PROTEIN)
    say(c, 7.95, y - 0.75, "four more enzymes", "mutedtext")


@figure("b1-14-with-and-without-brake", size=(FULL, 2.95), kind="graph",
        alt="The product P against time from 0 to 12. Both curves stand at 1 until time 2, when the use falls to one half. The curve without a brake rises slowly towards 2. The curve with a brake of h = 4 rises "
            "a little to 1.23 and stays there.")
def brake(c):
    page(c, FULL, 2.95)
    at = Frame(c, (1.2, 1.4, 10.3, 6.6), (0, 12), (0, 2.2), range(0, 13, 2), (0, 0.5, 1, 1.5, 2), "time, in units of the model", "product $P$")
    a, b = run(0, 0.5), run(4, 0.5)
    assert abs(b[-1][1] - rest(4, 0.5)) < 1e-3 and 1.98 < a[-1][1] < 2
    q = at(2, 0)
    c.segment(q, at(2, 2.1), color="muted", width=0.9, dash="dashed")
    say(c, q[0] + 0.12, at(0, 0.3)[1], "the use falls to one half", "mutedtext", "right")
    at.path(c, a[::10], BLUE, 2.2)
    at.path(c, b[::10], HOT, 2.2)
    say(c, 10.45, at(0, a[-1][1])[1], "no brake: 2", BLUE, "right")
    say(c, 10.45, at(0, b[-1][1])[1], "brake: 1.23", HOT, "right")


@figure("b1-14-check-demand-rises", size=(0.9 * FULL, 2.75), kind="graph",
        alt="The product P against time from 0 to 12 in two cells. Both lines stand at 1 until time 3. Then the line of cell V falls a little, to 0.75, and stays there. The line of cell W falls to 0.5.")
def demand(c):
    page(c, 0.9 * FULL, 2.75)
    at = Frame(c, (1.2, 1.35, 10.2, 6.1), (0, 12), (0, 1.3), range(0, 13, 3), (0, 0.5, 1), "time, in units of the model", "product $P$")
    v, w = run(4, 2, 3.0), run(0, 2, 3.0)
    assert round(v[-1][1], 2) == 0.75 and round(w[-1][1], 2) == 0.5
    at.path(c, v[::10], ORCHID, 2.2)
    at.path(c, w[::10], BLUE, 2.2)
    say(c, 10.35, at(0, v[-1][1])[1], "cell V", ORCHID, "right")
    say(c, 10.35, at(0, w[-1][1])[1], "cell W", BLUE, "right")


@figure("b1-14-problem-cut-line", size=(0.95 * FULL, 1.95), kind="map",
        alt="A line with the stations A, B, C, D and P. From C a side line goes down to X and Y. The piece from C to D is closed: a red bar with a cross stands on it. Between A, B and C stand arrows both ways.")
def cut(c):
    page(c, 0.95 * FULL, 1.95)
    y, low = 3.5, 1.1
    xs = {"A": 1.0, "B": 3.7, "C": 6.4, "D": 9.4, "P": 12.0}
    for a, b, both in (("A", "B", 1), ("B", "C", 1), ("C", "D", 0), ("D", "P", 0)):
        c.arrow((xs[a] + 0.45, y), (xs[b] - 0.45, y), color=RING if a != "C" else "muted", width=2.8, both=bool(both), dash="dashed" if a == "C" else "solid")
    m = (xs["C"] + xs["D"]) / 2
    c.segment((m, y - 0.45), (m, y + 0.45), color=HOT, width=3.4)
    say(c, m, y + 0.8, "closed", HOT)
    c.arrow((xs["C"] + 0.3, y - 0.36), (7.6, low + 0.4), color=FAT, width=2.8)
    c.arrow((8.3, low), (10.0, low), color=FAT, width=2.8)
    for n, x in xs.items():
        c.circle((x, y), 0.36, fill="white", color=RING, width=2.0)
        say(c, x, y, n)
    for n, x in (("X", 7.85), ("Y", 10.45)):
        c.circle((x, low), 0.36, fill="white", color=FAT, width=2.0)
        say(c, x, low, n)


@figure("b1-14-problem-yeast-curves", size=(0.95 * FULL, 2.95), kind="graph",
        alt="Loss of mass in grams at 0, 10, 20, 30, 40, 50 and 60 minutes for three glasses. A: 0, 0.3, 1.0, 1.9, 2.8, 3.7, 4.6. B: 0, 0.3, 1.0, 1.8, 2.2, 2.3, 2.3. C: 0, 0.1, 0.2, 0.4, 0.6, 0.9, 1.2.")
def yeast(c):
    page(c, 0.95 * FULL, 2.95)
    at = Frame(c, (1.1, 1.4, 10.9, 6.6), (0, 63), (0, 5), range(0, 61, 10), range(6), "time in minutes", "loss of mass, g")
    data = {"A": (0, 0.3, 1.0, 1.9, 2.8, 3.7, 4.6), "B": (0, 0.3, 1.0, 1.8, 2.2, 2.3, 2.3), "C": (0, 0.1, 0.2, 0.4, 0.6, 0.9, 1.2)}
    for (n, v), colour in zip(data.items(), (SUGAR, BLUE, ORCHID)):
        pts = [(10 * k, m) for k, m in enumerate(v)]
        at.path(c, pts, colour, 1.8)
        for p in pts:
            c.point(at(*p), color=colour, r=2.4)
        say(c, 11.0, at(0, v[-1])[1], f"glass {n}", colour, "right")
