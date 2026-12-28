"""M2 Chapter 11, Section 11.2: a line in which everybody makes one step, the walk of one empty place, many walks, and hops against distance. The moving twin of the first one is interactive/everybody-moves-one-step."""

from _m2_11 import *
from chb.figlib import WIDE


@figure("m2-11-everybody-moves-one-step", size=(FULL, 2.8), aspect="auto", kind="story",
        alt="Three rows, each with eight numbered positive ions and one empty place between two lines of chloride ions. Before: the empty place is at the right end. After 4 hops: ions 5 to 8 have moved one place to the right and are dark, and the empty place is in the middle. After 8 hops: all ions have moved one place, and the empty place is at the left end.")
def everybody(c):
    page(c, FULL, 2.8)
    s, x0 = 1.0, 3.3
    c.arrow((3.3, 6.6), (5.6, 6.6), color=GREY, width=1.6)
    words(c, 5.8, 6.6, "the field pushes positive charge", "right", "mutedtext", size="footnotesize")
    for y, n, name in ((5.1, 0, "before"), (3.05, 4, "after 4 hops"), (1.0, 8, "after 8 hops")):
        words(c, 0.25, y, name, "right", "mutedtext")
        for i in range(9):
            for k in (-1, 1):
                c.circle((x0 + s * i, y + 0.66 * k), 0.2, fill=tint(NEG, 0.8), color=NEG, width=0.7)
            if i == 8 - n:
                c.circle((x0 + s * i, y), 0.32, fill="white", color=POS, width=1.4, dash="dashed")
                continue
            done = i > 8 - n
            c.circle((x0 + s * i, y), 0.32, fill=tint(POS, 0.25 if done else 0.75), color=POS, width=1.0)
            words(c, x0 + s * i, y, str(i if done else i + 1), colour="white" if done else "ink")
            if done:
                c.arrow((x0 + s * i - 0.68, y), (x0 + s * i - 0.35, y), color=RED, width=1.1)
        words(c, 12.6, y, str(n), colour=RED)
    words(c, 12.6, 6.1, "steps", colour="mutedtext")


@figure("m2-11-walk-of-one-gap", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="Left, a net of points with six neighbours each, and the path of one empty place after 100 hops. It crosses its own way often and ends near its start. A dashed ring shows ten steps. Right, words: 100 hops, distance from the start 9.2 steps, way itself 100 steps.")
def one_gap(c):
    page(c, FULL, 2.9)
    s, mid = 0.27, (4.3, 3.7)
    at = net(mid[0], mid[1], s)
    for j in range(-12, 13):
        for i in range(-30, 31):
            p = at(i, j)
            if math.dist(p, mid) < 10.3 * s:
                c.circle(p, 0.028, fill="#C5CAD1", color="#C5CAD1", width=0.1)
    w = walk(random.Random(1), 100)
    c.circle(mid, 10 * s, fill="none", color=GREY, width=1.0, dash="dashed")
    c.path([at(*p) for p in w], color=TEAL, width=1.3)
    a, b = w[-1]
    dot(c, at(0, 0), INK2, 0.13)
    dot(c, at(a, b), RED, 0.13)
    far = math.sqrt(a * a + a * b + b * b)
    for y, ink, t in ((5.9, INK2, "start"), (5.35, RED, "after 100 hops")):
        dot(c, (9.1, y), ink, 0.13)
        words(c, 9.4, y, t, "right")
    for k, (t, ink) in enumerate((("ring: 10 steps from the start", "mutedtext"), (f"this walk: {far:.1f} steps", RED), ("the way itself: 100 steps", "ink"))):
        words(c, 9.0, 4.4 - 0.55 * k, t, "right", ink)
    note(c, 13.35, 0.45, "a program with dice")


@figure("m2-11-spread-of-many-walks", size=(FULL, 2.45), aspect="auto", kind="story",
        alt="Three clouds of 200 points each on the same scale, after 10, 40 and 160 hops. Each cloud has a dashed ring at the square root of the number of hops, 3.2, 6.3 and 12.6 steps. Four times more hops make the cloud twice as wide.")
def many(c):
    page(c, FULL, 2.45)
    s, rng = 0.088, random.Random(4)
    for x, n in ((2.1, 10), (6.1, 40), (10.9, 160)):
        at = net(x, 3.35, s)
        for _ in range(200):
            i, j = walk(rng, n)[-1]
            p = at(i, j)
            if abs(p[1] - 3.35) < 2.62 and abs(p[0] - x) < 2.45:
                c.circle((p[0] + rng.uniform(-0.03, 0.03), p[1] + rng.uniform(-0.03, 0.03)), 0.03, fill=TEAL, color=TEAL, width=0.1)
        c.circle((x, 3.35), math.sqrt(n) * s, fill="none", color=RED, width=1.6, dash="dashed")
        words(c, x, 0.42, f"{n} hops")


@figure("m2-11-far-in-hops-near-in-space", size=(FULL, 1.95), aspect="auto", kind="story",
        alt="A table for an empty place in salt at 1000 kelvin. After one second: 930 million hops, 37 centimetres of way, 12 micrometres from the start. After one minute: 56 thousand million hops, 22 metres of way, 94 micrometres. After one hour: 3.3 million million hops, 1300 kilometres of way, 0.73 millimetres.")
def table_of_ways(c):
    page(c, FULL, 1.95)
    table(c, 0.5, 4.35, (2.6, 4.6, 2.6, 3.0), (("after", "hops", "length of the way", "from the start"), ("one second", "930 million", "37 cm", "12 µm"), ("one minute", "56 thousand million", "22 m", "94 µm"), ("one hour", "3.3 million million", "1300 km", "0.73 mm")), line=0.85)
    note(c, 13.35, 0.4, "model: 1000 K, hill of 0.80 eV")


@figure("m2-11-check-four-times-longer", size=(WIDE, 2.3), aspect="auto", kind="graph",
        alt="Distance from the start against time in hours. A dot shows 20 micrometres after one hour. At four hours three open rings: A at 80, B at 40 and C at 20 micrometres.")
def four_times(c):
    page(c, WIDE, 2.3)
    at = plot(c, 1.6, 1.2, 6.9, 3.8, (0, 5), (0, 100), (0, 1, 2, 3, 4, 5), (0, 20, 40, 60, 80, 100), "time in hours", "distance in µm")
    dot(c, at(1, 20), TEAL)
    for t, y in (("A", 80), ("B", 40), ("C", 20)):
        dot(c, at(4, y), ROSE, 0.12, True)
        words(c, at(4, y)[0] + 0.25, at(4, y)[1], t, "right", ROSE)
    note(c, 10.7, 5.45, "invented")
