"""P10, Chapter 4, Section 4.3: where the background lives, thirty less twenty, two hours to share, Libby's ring and his three backgrounds, and the table of the check questions."""

from _p10_04 import *


@figure("p10-04-where-the-background-lives", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A room with walls of brick and a floor, with an empty counter on a table. Four kinds of arrows go to the counter: muons from the sky straight through the roof, gamma rays from the bricks and from the ground, rays of dust and gas in the air, and a few from the counter itself.")
def room(c):
    page(c, FULL, 3.1)
    x0, x1, y0, y1, t = 3.0, 10.2, 1.45, 6.0, 0.45
    brick = tint("#B45309", 0.62)
    for a, b, d, e in ((x0, y0, x0 + t, y1), (x1 - t, y0, x1, y1), (x0, y1 - t, x1, y1)):
        rect(c, a, b, d, e, colour=LINE, width=0.9, fill=brick, layer=BACK)
    y = y0 + 0.3
    while y < y1 - t:
        for a in (x0, x1 - t):
            c.segment((a, y), (a + t, y), color="#8C5A3C", width=0.5, layer=BACK)
        y += 0.3
    rect(c, 0.3, 0.3, 12.9, y0, colour=LINE, width=0.9, fill=tint(STONE, 0.6), layer=BACK)
    for k in range(26):
        if 15 <= k <= 18:
            continue
        c.circle((0.6 + 0.48 * k, 0.55 + 0.28 * ((k * 7) % 3)), 0.045, fill=STONE, layer=FILL)
    c.segment((5.2, 2.6), (8.7, 2.6), color=LINE, width=2.0)
    for x in (5.4, 8.5):
        c.segment((x, 2.6), (x, y0), color=LINE, width=1.6)
    counter(c, 5.6, 2.6, "clicks", 1.0)
    for x, a in ((5.9, 0.5), (7.3, 0.5)):
        c.path([(x + a, 7.4), (x, 3.55 if x < 6.5 else 3.95)], arrow="->", color="ink", width=1.6, layer=MARK)
    words(c, 8.05, 7.2, "muons from the sky", pos="right", gap=0)
    wave(c, x0 + t, 3.9, 5.5, 3.15)
    wave(c, x1 - t, 4.5, 8.45, 3.6)
    wave(c, 6.9, 1.0, 6.9, 2.5)
    words(c, 1.6, 4.3, ["walls:", "potassium,", "uranium,", "thorium"])
    words(c, 11.55, 4.5, ["walls", "again"])
    words(c, 8.55, 0.95, "the ground")
    for x, y in ((4.7, 5.2), (4.3, 4.6), (4.5, 2.2), (9.2, 5.1), (9.3, 2.3), (8.9, 3.0), (4.1, 3.0)):
        c.circle((x, y), 0.06, fill=ALPHA, layer=MARK)
    words(c, 0.3, 7.2, "dots in the air: daughters of radon", pos="right", gap=0)
    for x, y in ((4.75, 3.85), (9.2, 4.45), (7.2, 1.75)):
        words(c, x, y, "γ", colour=GAMMA)
    c.path([(11.0, 2.95), (8.45, 2.95)], arrow="->", color=LINE, width=1.1)
    words(c, 11.1, 2.85, ["the counter", "itself"], pos="right", gap=0)


@figure("p10-04-subtract-and-grow", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three bars. With the sample 30 plus or minus 5.5 clicks, without it 20 plus or minus 4.5, and the difference 10 plus or minus 7.1. The last bar is the shortest and has the longest line of doubt.")
def grow(c):
    page(c, FULL, 2.7)
    at = plot(c, (1.2, 1.2, 12.4, 5.7), (0, 3), (0, 40), (), (0, 10, 20, 30, 40), "", "clicks in ten minutes")
    for k, (v, u, col, w) in enumerate(((30, math.sqrt(30), COUNT, "with the sample"), (20, math.sqrt(20), GREY, "without it"), (10, math.sqrt(50), SAMPLE, "the difference"))):
        block(c, at, k + 0.25, k + 0.75, v, col, share=0.6)
        doubt(c, at, k + 0.5, v, u, cap=0.18, width=1.8)
        x = at(k + 0.5, v)[0]
        words(c, x, at(0, v + u)[1] + 0.32, f"{v} ± {u:.1f}")
        words(c, x, 0.78, w)
    says(c, 12.6, 6.3, "invented counts")


@figure("p10-04-how-to-share-an-hour", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The doubt of the net rate against the minutes for the sample out of 120. The curve is high at both ends and flat in the middle. Its lowest point is at 78 minutes with 0.37 per minute; at 60 minutes it is 0.39.")
def share(c):
    page(c, FULL, 2.8)

    def u(t):
        return math.sqrt(7 / t + 2 / (120 - t))

    best = 120 / (1 + math.sqrt(2 / 7))
    assert round(best) == 78 and round(u(best), 2) == 0.37 and round(u(60), 2) == 0.39
    at = plot(c, (1.4, 1.25, 12.4, 5.9), (0, 120), (0, 1.2), (0, 20, 40, 60, 80, 100, 120), (0, 0.4, 0.8, 1.2), "minutes for the sample; the rest of 120 is for the background", "doubt of the net rate, per minute")
    lo, hi = root(lambda t: u(t) - 1.2, 0.5, 60), root(lambda t: u(t) - 1.2, 80, 119.9)
    curve(c, at, u, lo, hi, colour=COUNT, width=2.0, n=300)
    for t, w, dx in ((60, "an hour for each: 0.39", -0.1), (best, "78 minutes: 0.37", 0.1)):
        x, y = at(t, u(t))
        mark(c, x, y, colour=SAMPLE)
        words(c, x + dx, y + (0.75 if t == 60 else -0.42), w, pos="center" if t == 60 else "right", gap=0)
    says(c, 12.6, 6.45, "computed")


@figure("p10-04-ring-of-guards", size=(FULL, 3.2), aspect="auto", kind="apparatus",
        alt="A round counter in the middle, seen from its end, with a closed ring of eleven smaller counters round it and thick iron outside. A muon comes from above through the iron, through two guard counters and the middle one: not counted. A decay in the sample at the wall of the middle counter clicks only there: counted.")
def guards(c):
    page(c, FULL, 3.2)
    x, y = 4.6, 4.05
    rect(c, x - 3.45, y - 3.45, x + 3.45, y + 3.45, colour=LINE, width=1.0, fill=tint(METAL, 0.45), layer=BACK)
    rect(c, x - 2.25, y - 2.25, x + 2.25, y + 2.25, colour=LINE, width=1.0, fill="#ffffff", layer=BACK)
    n = 11
    big = 1.55
    small = big * math.sin(math.pi / n)
    middle = big - small - 0.08
    hits = []
    a, b = (x + 1.0, 7.95), (x - 0.62, 0.25)
    ux, uy = b[0] - a[0], b[1] - a[1]
    for k in range(n):
        p = (x + big * math.sin(2 * math.pi * k / n), y + big * math.cos(2 * math.pi * k / n))
        far = abs((p[0] - a[0]) * uy - (p[1] - a[1]) * ux) / math.hypot(ux, uy)
        hit = far < small * 0.95
        hits.append(hit)
        c.circle(p, small, fill=tint(SAMPLE, 0.45) if hit else tint(GREY, 0.8), color=LINE, width=1.0, layer=FILL)
    assert sum(hits) == 2
    c.circle((x, y), middle, fill=tint(COUNT, 0.82), color=COUNT, width=1.6, layer=FILL)
    c.path([a, b], arrow="->", color="ink", width=1.8, layer=MARK)
    s = (x - 0.62, y - 0.3)
    c.circle(s, 0.12, fill=SAMPLE, color=LINE, width=0.8, layer=LABEL)
    arrow(c, s[0] + 0.12, s[1] + 0.1, x - 0.12, y + 0.42, colour=BETA, width=1.8)
    words(c, x - 2.85, y + 2.85, "iron")
    for yy, (px, py), lines_ in ((6.95, (x + 1.05, 7.0), ["a muon: the ring clicks,", "the middle is switched off"]), (4.65, (x + middle, y + 0.35), ["the counter", "with the sample"]), (2.75, (x + 1.62, y - 0.75), ["the ring", "of guards"]),):
        words(c, 8.75, yy, lines_, pos="right", gap=0)
        c.segment((8.65, yy), (px, py), color=GREY, width=0.9, layer=LABEL)
    words(c, 8.75, 1.1, ["β of the sample (blue):", "only the middle clicks"], pos="right", gap=0)


@figure("p10-04-libby-three-backgrounds", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="Three bars for the clicks per minute without a sample: 500 for the bare counter, 100 in eight inches of iron, and 1 to 6 with a ring of guard counters as well.")
def three(c):
    page(c, FULL, 1.9)
    for k, (w, v) in enumerate((("bare", 500), ("in iron", 100), ("iron and ring", 3))):
        y = 3.75 - 1.05 * k
        words(c, 2.75, y, w, pos="left", gap=0)
        rect(c, 2.95, y - 0.28, 2.95 + 7.6 * v / 500, y + 0.28, colour=GREY, width=1.0, fill=tint(COUNT, 0.55), layer=FILL)
        words(c, 2.95 + 7.6 * (v if v > 3 else 7) / 500 + 0.15, y, ("about 500", "about 100", "1 to 6")[k], pos="right", gap=0)
    c.segment((2.95 + 7.6 / 500, 1.65), (2.95 + 7.6 * 6 / 500, 1.65), color="ink", width=2.2, layer=MARK)
    words(c, 6.7, 0.55, "clicks per minute without a sample", colour="mutedtext")
    says(c, 12.9, 4.5, "measured by Libby")


def table_of(c, xs, y, head, rows, step=0.62):
    """Words in columns: the head line in grey, a line under it, and the rows."""
    for x, w in zip(xs, head, strict=True):
        words(c, x, y, w, colour="mutedtext")
    c.segment((0.6, y - 0.36), (W - 0.6, y - 0.36), color=LINE, width=0.9)
    for k, row in enumerate(rows):
        for x, w in zip(xs, row, strict=True):
            words(c, x, y - 0.36 - step * (k + 0.62), w)
    c.segment((0.6, y - 0.5 - step * len(rows)), (W - 0.6, y - 0.5 - step * len(rows)), color=LINE, width=0.9)


@figure("p10-04-check-net-rate", size=(FULL, 1.35), aspect="auto", kind="drawing",
        alt="A table with invented counts. Sample P: 180 clicks in 10 minutes, background 600 clicks in 60 minutes. Sample Q: 52 clicks in 4 minutes, background 40 clicks in 4 minutes.")
def net(c):
    page(c, FULL, 1.35)
    table_of(c, (1.6, 5.0, 9.9), 2.85, ("sample", "with the sample", "empty holder"), (("P", "180 clicks in 10 minutes", "600 clicks in 60 minutes"), ("Q", "52 clicks in 4 minutes", "40 clicks in 4 minutes")))
    says(c, W - 0.6, 0.35, "invented")


@figure("p10-04-check-same-stone-two-counters", size=(FULL, 1.35), aspect="auto", kind="drawing",
        alt="A table with invented numbers for one stone. Counter 1: net rate 240 per minute, efficiency 10 percent. Counter 2: net rate 36 per minute, efficiency 1.5 percent.")
def two(c):
    page(c, FULL, 1.35)
    assert abs(240 / 60 / 0.10 - 40) < 1e-9 and abs(36 / 60 / 0.015 - 40) < 1e-9
    table_of(c, (2.0, 6.0, 10.4), 2.85, ("counter", "net rate of the stone", "counting efficiency"), (("1", "240 per minute", r"10\,\%"), ("2", "36 per minute", r"1.5\,\%")))
    says(c, W - 0.6, 0.35, "invented")
