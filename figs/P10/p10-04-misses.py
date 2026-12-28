"""P10, Chapter 4, Section 4.5: rays that miss a window, a door that closes, and a counter that lags."""

from _p10_04 import *


@figure("p10-04-rays-that-miss", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="A small source with 24 rays to all sides, drawn twice with the same round window seen from the side. Near the source the window catches five of the rays, twice as far away three.")
def miss(c):
    page(c, FULL, 2.4)
    seen = []
    for x, y, d in ((2.6, 3.35, 1.05), (8.6, 3.35, 2.1)):
        half, n = 0.75, 0
        for k in range(24):
            a = 2 * math.pi * k / 24
            hit = math.cos(a) > 0 and abs(d * math.tan(a)) <= half
            n += hit
            r = d / math.cos(a) - 0.03 if hit else 2.0
            c.path([(x + 0.16 * math.cos(a), y + 0.16 * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a))], arrow="->", color=GAMMA if hit else "#A3B8AA", width=2.0 if hit else 1.1, layer=MAIN)
        seen.append(n)
        c.circle((x, y), 0.14, fill=SAMPLE, color=LINE, width=0.9, layer=MARK)
        rect(c, x + d, y - half, x + d + 1.5, y + half, colour=LINE, width=1.1, fill=tint(METAL, 0.5), layer=LABEL)
        c.segment((x + d, y - half), (x + d, y + half), color=SAMPLE, width=2.8, layer=LABEL)
        words(c, x + 0.3, 0.75, f"{n} of 24 rays")
    assert seen == [5, 3]
    words(c, 12.45, 5.55, "γ", colour=GAMMA)


@figure("p10-04-two-clicks-in-one", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Two rows over a line of time. Upper row: nine rays arrive at uneven distances. Lower row: after each counted ray a grey block shows that the counter is blind. Three of the nine rays fall into a block and are not counted, six are counted.")
def door(c):
    page(c, FULL, 1.95)
    t, blind = [0.4, 1.9, 2.3, 4.1, 5.0, 6.2, 6.55, 6.85, 9.1], 0.8
    free, good = -1.0, []
    for x in t:
        if x >= free:
            good.append(x)
            free = x + blind
    assert len(t) == 9 and len(good) == 6
    x0 = 2.4
    c.path([(x0, 1.0), (x0 + 10.4, 1.0)], arrow="->", color=LINE, width=1.1)
    words(c, x0 + 9.9, 0.6, "time", colour="mutedtext")
    for x in t:
        ok = x in good
        c.path([(x0 + x, 4.15), (x0 + x, 3.05)], arrow="->", color=GAMMA if ok else WRONG, width=1.8)
        if not ok:
            cross(c, x0 + x, 2.65, r=0.13)
    for x in good:
        rect(c, x0 + x, 1.0, x0 + x + blind, 1.9, colour=GREY, width=0.9, fill=tint(GREY, 0.65), layer=FILL)
        c.segment((x0 + x, 1.0), (x0 + x, 2.35), color=COUNT, width=2.6, layer=MARK)
    words(c, 0.2, 3.6, "rays (γ)", pos="right", gap=0)
    words(c, 0.2, 2.1, "clicks", pos="right", gap=0)
    words(c, 0.2, 1.45, "blind time", pos="right", gap=0, colour="mutedtext")
    says(c, 12.8, 4.65, "drawn, not measured")


@figure("p10-04-rate-that-lags", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Shown rate against true rate up to 30,000 per second for a dead time of 100 microseconds. A thin straight line is a perfect counter. A blue line bends and climbs slowly to 7500. A dashed line reaches its top of 3679 at 10,000 and falls to about 1500.")
def lags(c):
    page(c, FULL, 3.1)
    td = 1e-4
    at = plot(c, (1.6, 1.3, 12.2, 6.3), (0, 30), (0, 10), (0, 5, 10, 15, 20, 25, 30), (0, 2, 4, 6, 8, 10), "true rate, in thousand rays per second", "shown rate, in thousand clicks per second")

    def one(r):
        return r / (1 + r * 1e3 * td)

    def other(r):
        return r * math.exp(-r * 1e3 * td)

    assert round(1000 * other(10)) == 3679 and abs(one(10) - 5) < 1e-9 and abs(one(2.5) - 2) < 1e-9
    c.segment(at(0, 0), at(10, 10), color=GREY, width=1.0)
    curve(c, at, one, 0, 30, colour=PULL, width=2.2)
    curve(c, at, other, 0, 30, colour=SAMPLE, width=2.2, dash="dashed")
    words(c, *at(12.0, 9.3), "perfect", pos="right", gap=0, colour="mutedtext")
    words(c, *at(20.5, 7.5), "blind for a fixed time", colour=PULL)
    words(c, *at(22, 4.0), "each ray starts the time again", colour=SAMPLE)
    x, y = at(10, other(10))
    mark(c, x, y, colour=SAMPLE)
    words(c, x, y + 0.32, "3679")
    mark(c, *at(10, 5))
    words(c, at(10, 5)[0] - 0.12, at(10, 5)[1] + 0.3, "5000", pos="left", gap=0)
    says(c, 12.5, 6.9, r"model, dead time 100 µs")
