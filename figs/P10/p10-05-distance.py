"""P10, Chapter 5, Section 5.6, the first lab and the summary: the square of the distance, three ways to get less, the two lines of the lab, the chapter on one page."""

import csv
import os

# names
from _p10_rys import ALPHA, BACK, BETA, COUNT, DATA, FULL, GAMMA, GREY, LABEL, LEAD, LINE, MAIN, SAMPLE, STONE, WATER, W, alpha, dot, figure, half, line, math, page, person, rect, ring, says, share, small, stone, tint, wave, words
# end


@figure("p10-05-square-of-the-distance", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A small source on the left and three square screens behind each other, at one, two and three metres. Nine rays from the source fall on one tile on the first screen, on four tiles on the second and on nine tiles on the third.")
def square(c):
    page(c, FULL, 2.2)
    x0, y0, s = 1.0, 3.05, 1.12

    def at(d, u, v):
        return x0 + 3.55 * d + 0.42 * s * u, y0 + s * v + 0.12 * s * u
    rays = [(u / 3, v / 3) for u in (-1, 0, 1) for v in (-1, 0, 1)]
    for d in (3, 2, 1):
        a = d / 2
        c.path([at(d, -a, -a), at(d, a, -a), at(d, a, a), at(d, -a, a)], closed=True, color=LINE, width=1.1, fill=tint(COUNT, 0.82))
        for k in range(1, d):
            q = -a + k
            c.segment(at(d, q, -a), at(d, q, a), color=LINE, width=0.8)
            c.segment(at(d, -a, q), at(d, a, q), color=LINE, width=0.8)
        for u, v in rays:
            c.segment(at(d - 1, u * (d - 1), v * (d - 1)), at(d, u * d, v * d), color=GAMMA, width=1.0)
        for u, v in rays:
            dot(c, *at(d, u * d, v * d), GAMMA, 0.055)
    dot(c, x0, y0, SAMPLE, 0.17)
    words(c, x0, y0 - 0.5, "source")
    for d, t, n in ((1, "1 m", "one tile"), (2, "2 m", "four tiles"), (3, "3 m", "nine tiles")):
        words(c, at(d, 0, 0)[0], 0.62, [t, n], line=0.38)


@figure("p10-05-three-ways-to-get-less", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Five bars of the dose that is left, in percent. One metre, one hour and nothing in between: 100. Three metres: 11. Twenty minutes: 33. One centimetre of lead: 29. All three together: 1.")
def ways(c):
    page(c, FULL, 2.5)
    lead = share("lead", 661.7, 1.0)
    rows = (("one metre, one hour, no layer", 1.0, "100", GREY), ("three metres", 1 / 9, "11", COUNT), ("twenty minutes", 1 / 3, "33", COUNT), ("one centimetre of lead", lead, "29", COUNT), ("all three", lead / 27, "about 1", SAMPLE))
    x0, x1 = 5.2, 12.0
    for v in (0, 50, 100):
        x = x0 + (x1 - x0) * v / 100
        c.segment((x, 0.95), (x, 6.0), color="light", width=0.7, layer=BACK)
        words(c, x, 0.65, str(v))
    words(c, (x0 + x1) / 2, 0.22, "dose that is left, percent", colour="mutedtext")
    for k, (t, v, shown, colour) in enumerate(rows):
        y = 5.55 - 1.0 * k
        rect(c, x0, y - 0.3, x0 + (x1 - x0) * v, y + 0.3, colour=colour, width=1.0, fill=tint(colour, 0.6))
        words(c, x0 - 0.15, y, t, pos="left", gap=0)
        words(c, x0 + (x1 - x0) * v + 0.15, y, shown, pos="right", gap=0)
        assert round(100 * v) == int(shown.split()[-1])
    c.segment((x0, 0.95), (x0, 6.0), width=0.9)


def read(name):
    with open(os.path.join(DATA, "rys-counts", "extract", name), encoding="utf-8") as f:
        rows = list(csv.reader(r for r in f if not r.startswith("#")))[1:]
    return [tuple(float(v) for v in r) for r in rows]


@figure("p10-05-lab-two-lines", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two graphs with open rings for invented counts. Left, the net rate falls from 2,000 at 10 centimetres to 127 at 40, along a straight line with both scales in steps of ten; the ring at 28 centimetres lies a little below it. Right, the net rate falls from 511 without lead to 43 behind 20 millimetres, along a straight line; grey rings above it bend away at the lower end.")
def two(c):
    page(c, FULL, 2.9)
    (minutes, n), = read("background.csv")
    back = n / minutes

    def axes(x0, xs, ys, logx, xticks, yticks, xlabel):
        box = (x0, 1.25, x0 + 4.8, 6.1)
        f = math.log if logx else (lambda v: v)

        def at(x, y):
            return box[0] + (box[2] - box[0]) * (f(x) - f(xs[0])) / (f(xs[1]) - f(xs[0])), box[1] + (box[3] - box[1]) * math.log(y / ys[0]) / math.log(ys[1] / ys[0])
        for v in yticks:
            p = at(xs[0], v)
            c.segment(p, (box[2], p[1]), color="light", width=0.6, layer=BACK)
            words(c, p[0] - 0.12, p[1], f"{v:,}" if v >= 10000 else str(v), pos="left", gap=0)
        for v in xticks:
            p = at(v, ys[0])
            c.segment((p[0], p[1] - 0.08), p, width=0.8)
            words(c, p[0], p[1] - 0.32, str(v))
        c.path([(box[0], box[1]), (box[2] + 0.25, box[1])], arrow="->", width=1.0)
        c.path([(box[0], box[1]), (box[0], box[3] + 0.3)], arrow="->", width=1.0)
        words(c, (box[0] + box[2]) / 2, 0.45, xlabel, colour="mutedtext")
        words(c, box[0] - 0.25, box[3] + 0.58, "counts per minute", pos="right", colour="mutedtext")
        return at

    def bar(at, x, y, u, colour="ink"):
        c.segment(at(x, y - u), at(x, y + u), color=colour, width=1.1)

    at = axes(1.3, (8.5, 50), (80, 3000), True, (10, 14, 20, 28, 40), (100, 200, 500, 1000, 2000), "distance in cm")
    pts = [(d, k / 5 - back, math.sqrt(k) / 5) for d, k in read("distance.csv")]
    weight = sum((d * d * r) / (d * d * u) ** 2 for d, r, u in pts) / sum(1 / (d * d * u) ** 2 for d, r, u in pts)
    assert [round(r) for _, r, _ in pts] in ([2013, 1035, 507, 239, 127], [2014, 1035, 507, 240, 127], [2013, 1035, 507, 240, 127])
    line(c, at, [(9, weight / 81), (46, weight / 46**2)], GAMMA, 1.6)
    for d, r, u in pts:
        bar(at, d, r, u)
        ring(c, *at(d, r))
    words(c, *at(23, 1500), ["the line of", "the square"], colour=GAMMA)
    at = axes(8.0, (0, 21), (30, 1000), False, (0, 5, 10, 15, 20), (50, 100, 200, 500, 1000), "lead in mm")
    pts = [(x, k / 5 - back, math.sqrt(k) / 5) for x, k in read("lead.csv")]
    w = [(r / u) ** 2 for _, r, u in pts]
    sx, sy = sum(a * p[0] for a, p in zip(w, pts)) / sum(w), sum(a * math.log(p[1]) for a, p in zip(w, pts)) / sum(w)
    slope = sum(a * (p[0] - sx) * (math.log(p[1]) - sy) for a, p in zip(w, pts)) / sum(a * (p[0] - sx) ** 2 for a, p in zip(w, pts))
    assert abs(math.log(2) / -slope - 5.64) < 0.02, math.log(2) / -slope
    line(c, at, [(x, math.exp(sy + slope * (x - sx))) for x in (0, 20.5)], GAMMA, 1.6)
    for x, r, u in pts:
        ring(c, *at(x, r + back), colour=GREY, r=0.07)
        bar(at, x, r, u)
        ring(c, *at(x, r))
    words(c, *at(14.5, 310), ["half layer", "5.6 mm"], colour=GAMMA)
    says(c, W - 0.05, 0.12, "invented counts")


@figure("p10-05-summary-range-and-half", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="Three rows. Above, a heavy ball ends at a wall, and beside it a curve falls by half in each of four equal layers. In the middle, a photon at three small atoms: one electron takes all, one takes a part, a pair. Below, a person far from a source, a clock with a short time, and a layer between source and person.")
def summary(c):
    page(c, FULL, 3.5)
    h = 2.54 * 3.5
    for y in (2.75, 5.7):
        c.segment((0.1, y), (W - 0.1, y), color="light", width=0.9)
    # above
    y = 7.2
    alpha(c, 0.7, y, 0.24)
    c.segment((0.95, y), (4.0, y), color=ALPHA, width=2.6)
    rect(c, 3.85, y - 0.8, 4.4, y + 0.8, colour=LINE, width=1.0, fill=tint(STONE, 0.7), layer=BACK)
    dot(c, 4.0, y, ALPHA, 0.09)
    words(c, 2.4, h - 0.3, "a charge: a range")
    words(c, 5.3, y, ["behind it", "nothing"])
    words(c, 10.2, h - 0.3, "a photon: a half layer")
    b, w, top = 6.2, 1.25, 1.7
    for k in range(4):
        rect(c, 7.6 + k * w, b, 7.6 + (k + 1) * w, b + top, colour=WATER, width=0.7, fill=tint(WATER, 0.88 if k % 2 else 0.8), layer=BACK)
        words(c, 7.6 + (k + 1) * w, b - 0.25, ("1/2", "1/4", "1/8", "1/16")[k])
    c.path([(7.6 + w * k / 20, b + top * 0.5 ** (k / 20)) for k in range(81)], color=GAMMA, width=2.0)
    # middle
    y = 4.35
    for k, t in enumerate(("one takes all", "one takes a part", "a pair")):
        x = 2.1 + 4.5 * k
        words(c, x, 3.1, t)
        c.circle((x, y), 0.7, fill=None, color=GREY, width=0.7)
        dot(c, x, y, SAMPLE, 0.11)
        stop = x - 0.5 if k == 0 else x + 0.55 if k == 1 else x
        v = y + (0.42 if k < 2 else 0.2)
        wave(c, x - 1.6, v, stop, v, GAMMA, 0.07, 0.2, 1.4, tip=False)
        if k == 2:
            for s, sign, colour in ((1, "+", SAMPLE), (-1, "-", BETA)):
                c.path([(x + 0.05, v), (x + 1.15, v + 0.65 * s)], color=colour, width=1.5, arrow="->")
                small(c, x + 1.3, v + 0.72 * s, sign, colour, 0.12)
        else:
            c.path([(stop + 0.05, v), (stop + 0.95, v + (0.45 if k == 0 else -0.6))], color=BETA, width=1.5, arrow="->")
            small(c, stop + 1.1, v + (0.52 if k == 0 else -0.68), "-", BETA, 0.12)
            if k == 1:
                wave(c, stop + 0.03, v + 0.06, stop + 1.0, v + 0.72, GAMMA, 0.08, 0.36, 1.4)
    # below
    for k, t in enumerate(("distance", "time", "a layer")):
        words(c, 2.1 + 4.5 * k, 0.3, t)
    y = 0.95
    stone(c, 0.6, y, 0.45)
    c.path([(1.05, y + 0.15), (3.35, y + 0.15)], arrow="<->", width=0.9)

    person(c, 3.7, y - 0.15, 1.45)
    x, v = 6.6, 1.55
    c.circle((x, v), 0.72, fill="#ffffff", color=LINE, width=1.2)
    arc = [(x, v)] + [(x + 0.64 * math.sin(math.radians(6 * m)), v + 0.64 * math.cos(math.radians(6 * m))) for m in range(21)]
    c.path(arc, closed=True, color=None, width=0, fill=tint(COUNT, 0.5))
    for m in range(12):
        s, q = math.sin(math.radians(30 * m)), math.cos(math.radians(30 * m))
        c.segment((x + 0.62 * s, v + 0.62 * q), (x + 0.72 * s, v + 0.72 * q), width=0.8)
    c.segment((x, v), (x, v + 0.6), width=1.4)
    stone(c, 9.6, y, 0.45)
    rect(c, 10.9, y - 0.15, 11.25, y + 1.5, colour=LEAD, width=0.9, fill=tint(LEAD, 0.6))
    person(c, 12.4, y - 0.15, 1.45)
    wave(c, 10.0, y + 0.3, 10.85, y + 0.3, GAMMA, 0.06, 0.22, 1.3)
    assert round(half("water", 661.7), 1) == 8.1
