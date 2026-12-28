"""P10, Chapter 4, the opening and Section 4.1: twelve and seven, three views, a hundred minutes, the doubt in percent, two pairs."""

from _p10_04 import *


@figure("p10-04-opening-twelve-and-seven", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Two pictures side by side. In both the same piece of stone lies before the window of the same counter. In the first minute the display shows 12, in the second minute 7.")
def opening(c):
    page(c, FULL, 1.75)
    c.segment((W / 2, 0.4), (W / 2, 4.1), color="muted", width=0.6)
    for x, w, n in ((0.55, "first minute", "12"), (W / 2 + 0.45, "second minute", "7")):
        c.segment((x, 0.95), (x + 5.6, 0.95), color=LINE, width=1.4)
        stone(c, x + 0.95, 0.95, 1.25)
        counter(c, x + 2.25, 0.95, n, 1.2)
        words(c, x + 2.8, 3.65, w)
        words(c, x + 2.8, 0.5, "the same stone, the same place", colour="mutedtext")


@figure("p10-04-three-views-counting", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three pictures. For the eye: a stone before a counter that shows 12. The atoms: a field of many discs, of which five decay now and send rays in all directions, and only one ray meets the window. "
            "On paper: 12 plus or minus the root of 12, that is 12 plus or minus 3.5, over a small bar chart of the chance of each count.")
def views(c):
    page(c, FULL, 2.6)
    for x in (4.2, 8.9):
        c.segment((x, 0.3), (x, 6.2), color="muted", width=0.6)
    for x, w in ((2.1, "for the eye"), (6.55, "the atoms"), (11.05, "on paper")):
        words(c, x, 6.0, w)
    c.segment((0.3, 2.4), (3.9, 2.4), color=LINE, width=1.3)
    stone(c, 0.95, 2.4, 0.85)
    counter(c, 1.75, 2.4, "12", 0.75)
    words(c, 2.1, 1.3, ["a stone, a counter,", "one minute"], colour="mutedtext")
    now = {(1, 1): (100, 0.85), (4, 3): (8, 1.72), (3, 5): (70, 0.8), (0, 4): (165, 0.45), (3, 0): (300, 0.5)}
    for i in range(6):
        for j in range(7):
            p = (4.75 + 0.42 * i, 2.3 + 0.42 * j)
            hit = (i, j) in now
            c.circle(p, 0.14, fill="#ffffff" if hit else tint(SAMPLE, 0.35), color=SAMPLE, width=1.3 if hit else 0.7, layer=MARK)
    for (i, j), (a, long_) in now.items():
        x, y = 4.75 + 0.42 * i, 2.3 + 0.42 * j
        a = math.radians(a)
        arrow(c, x + 0.16 * math.cos(a), y + 0.16 * math.sin(a), x + long_ * math.cos(a), y + long_ * math.sin(a), colour=BETA, width=1.4)
    words(c, 7.65, 4.05, "β", colour=BETA)
    rect(c, 8.2, 3.2, 8.7, 4.4, colour=LINE, width=1.0, fill=tint(METAL, 0.5), layer=FILL)
    c.segment((8.2, 3.2), (8.2, 4.4), color=SAMPLE, width=2.4, layer=MARK)
    words(c, 6.55, 1.3, ["few decay now, and", "most rays miss"], colour="mutedtext")
    words(c, 11.05, 5.25, r"$12 \pm \sqrt{12}$")
    words(c, 11.05, 4.65, r"$= 12 \pm 3.5$")
    at = plot(c, (9.5, 2.3, 12.6, 3.9), (0, 24), (0, 0.13), (0, 12, 24), ())
    bars(c, at, [(n, chance(n, 12)) for n in range(1, 24)], wide=1.0)
    words(c, 11.05, 1.3, ["the chance of each", "count, computed"], colour="mutedtext")


@figure("p10-04-hundred-minutes-of-the-same", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="A hundred counts of one minute each against the number of the minute, simulated. They jump between 3 and 17 around a line at 9.5. A grey band from 6.4 to 12.6 holds 64 of them. Minute 16 has 3 clicks, and from minute 81 to 86 the counts are 4, 8, 9, 11, 13 and 13.")
def hundred(c):
    rows = [int(r["clicks"]) for r in table("hundred.csv")]
    assert len(rows) == 100 and min(rows) == rows[15] == 3 and max(rows) == 17 and rows[80:86] == [4, 8, 9, 11, 13, 13] and sum(7 <= v <= 12 for v in rows) == 64
    page(c, FULL, 2.9)
    at = plot(c, (1.0, 1.25, 12.7, 6.2), (0, 101), (0, 20), (1, 20, 40, 60, 80, 100), (0, 5, 10, 15, 20), "minute", "clicks")
    (x0, y0), (x1, y1) = at(0, 9.5 - math.sqrt(9.5)), at(101, 9.5 + math.sqrt(9.5))
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, width=0, fill=tint(GREY, 0.82), layer=BACK)
    c.segment(at(0, 9.5), at(101, 9.5), color=SAMPLE, width=1.6)
    line(c, at, [(k + 1, v) for k, v in enumerate(rows)], colour="#7FB0B0", width=0.7)
    for k, v in enumerate(rows):
        ring(c, *at(k + 1, v), colour=COUNT, r=0.06)
    x, y = at(16, 3)
    words(c, x + 0.15, y - 0.35, "minute 16", pos="right", gap=0)
    x, y = at(83.5, 14.6)
    words(c, x, y + 0.5, "81 to 86")
    c.path([(at(81, 0)[0], y), (at(81, 0)[0], y + 0.2), (at(86, 0)[0], y + 0.2), (at(86, 0)[0], y)], color=LINE, width=1.0)
    says(c, 12.75, 6.55, "simulated, seed 4")


@figure("p10-04-longer-is-surer", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The doubt in percent against the number of clicks, both axes in powers of ten. A straight line falls from 100 percent at 1 click to 0.1 percent at a million. Marks at 100 clicks with 10 percent, 400 with 5 percent and 10,000 with 1 percent.")
def longer(c):
    page(c, FULL, 3.0)
    at = powers(c, (1.9, 1.3, 12.5, 6.4), (1, 1e6), (0.1, 100), [(0, "1"), (1, "10"), (2, "100"), (3, "1000"), (4, "10,000"), (5, "100,000"), (6, "1,000,000")],
                [(-1, r"0.1\,\%"), (0, r"1\,\%"), (1, r"10\,\%"), (2, r"100\,\%")], "clicks", "doubt, in percent of the count")
    curve(c, at, lambda u: 100 / math.sqrt(u), 1, 10, colour=COUNT)
    c.path([at(10**(k / 10), 100 / math.sqrt(10**(k / 10))) for k in range(61)], color=COUNT, width=2.0)
    for n, w in ((100, r"100: 10\,\%"), (400, r"400: 5\,\%"), (10000, r"10,000: 1\,\%")):
        x, y = at(n, 100 / math.sqrt(n))
        mark(c, x, y)
        words(c, x + 0.12, y + 0.28, w, pos="right", gap=0)
    says(c, 12.5, 6.75, "computed")


@figure("p10-04-check-same-or-changed", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two graphs with two counts each, invented, with bars as long as the root of the count. Left: 25 and 36, and the bars overlap. Right: 400 and 520, and the bars are far apart.")
def pairs(c):
    page(c, FULL, 2.3)
    for x0, top, ticks, two in ((1.1, 50, (0, 10, 20, 30, 40, 50), (25, 36)), (7.9, 600, (0, 200, 400, 600), (400, 520))):
        at = plot(c, (x0, 1.0, x0 + 4.7, 4.8), (0, 3), (0, top), (), ticks, "", "clicks")
        for k, v in enumerate(two):
            doubt(c, at, k + 1, v, math.sqrt(v), colour=COUNT)
            ring(c, *at(k + 1, v), colour=COUNT)
            x, y = at(k + 1, v)
            words(c, x + 0.2, y, str(v), pos="right", gap=0)
            words(c, at(k + 1, 0)[0], 0.62, ("first", "second")[k])
    says(c, 12.75, 5.5, "invented")
