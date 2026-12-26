"""E2, Chapter 1, Section 4: the tap is turned down, the source stops, and the source stands still. Also the wrong curve."""

from _e2_01 import (
    COMPUTED,
    FULL,
    GREY,
    STUFF,
    Plot,
    after,
    figure,
    follow,
    np,
    page,
    words,
)


@figure("e2-01-tap-turned-down", size=(FULL, 2.6), kind="graph",
        alt="The store against time in days. It stands at 100 until time zero. Then it falls, to 67 after one day and 52 after three days, and comes near to a dashed line at 50. Open dots in steps of a tenth of a day lie a little below the line.")
def down(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.6, 1.15, 12.9, 5.85), (-1, 5), (0, 110))
    p.axes((-1, 0, 1, 2, 3, 4, 5), (0, 25, 50, 75, 100), "time in days", "store in units")
    p.level(50, 0, 5, color=GREY)
    p.upright(0, 0, 110, color=GREY)
    p.points([-1, 0], [100, 100], COMPUTED, 1.8)
    p.curve(lambda t: after(t, 100, 50, 1), 0, 5, color=COMPUTED, width=1.8)
    m, seen = 100.0, []
    for k in range(51):
        if k:
            m += 0.1 * (50 - m)
        seen.append(m)
    p.dots(np.arange(51)[::2] * 0.1, seen[::2], r=1.6, hollow=True)
    p.text(0.1, 105, "the source is halved", pos="right")
    p.text(2.3, 40, r"the new steady state: a half")
    p.show("after 1 day: 67", (1.5, 84), 1.04, 69, pos="right", gap=2)


@figure("e2-01-box-with-a-tap", size=(FULL, 2.7), kind="graph",
        alt="The store against time in years, from a store of 500. Two curves end at 1000. One has the double source and a residence time of 10 years, and it is nearly there after 30 years. The other has the old source and a residence time of 20 years, and it needs 60 years. A level line at 500 shows the box that nobody touched.")
def box(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.7, 1.15, 12.9, 6.1), (0, 60), (0, 1100))
    p.axes((0, 10, 20, 30, 40, 50, 60), (0, 250, 500, 750, 1000), "time in years", "store in units")
    p.level(1000, color=GREY)
    p.level(500, color=GREY, width=1.2, dash="solid")
    p.curve(lambda t: after(t, 500, 1000, 10), color=STUFF, width=1.8)
    p.curve(lambda t: after(t, 500, 1000, 20), color=COMPUTED, width=1.8, dash="densely dashed")
    p.text(12.5, 945, "double source", STUFF, pos="left")
    p.text(27, 790, "double residence time", COMPUTED, pos="right")
    p.text(30, 445, "nothing changed: source 50, residence time 10 years")


@figure("e2-01-what-is-left", size=(FULL, 2.6), kind="graph",
        alt="The share that is left, falling from 100 percent. Dots mark 37 percent after one residence time, 14 percent after two and 5 percent after three. A dashed line at 0.69 meets the curve at 50 percent.")
def left(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.6, 1.15, 12.9, 5.85), (0, 4), (0, 105))
    p.axes((0, 1, 2, 3, 4), (0, 25, 50, 75, 100), "time in residence times", "percent left")
    p.curve(lambda t: 100 * np.exp(-t), color=COMPUTED, width=1.8)
    p.points([0, 0.693, 0.693], [50, 50, 0], GREY, 1.0, "dashed")
    p.text(0.78, 56, "half, at 0.69", pos="right")
    for t, said in ((1, "37"), (2, "14"), (3, "5")):
        y = 100 * np.exp(-t)
        p.dots([t], [y], r=2.8, color=COMPUTED)
        p.text(t + 0.05, y + 8, rf"\textbf{{{said} percent}}", COMPUTED, pos="right")


@figure("e2-01-three-stops", size=(FULL, 2.8), kind="graph",
        alt="One falling curve with three scales below it. The scale of sulfate goes to 16 days, that of methane to 36 years, and that of CFC-11 to 200 years. Dashed lines mark one, two and three residence times.")
def stops(c):
    page(c, FULL, 2.8)
    p = Plot(c, (3.0, 3.1, 12.9, 6.35), (0, 4), (0, 105))
    p.axes((), (0, 50, 100), "", "percent left")
    p.curve(lambda t: 100 * np.exp(-t), color=COMPUTED, width=1.8)
    for t in (1, 2, 3):
        c.segment(p.at(t, 0), p.at(t, 100 * np.exp(-t)), color=GREY, width=0.8, dash="dashed")
        p.dots([t], [100 * np.exp(-t)], r=2.4, color=COMPUTED)
        p.text(t + 0.05, 100 * np.exp(-t) + 11, ("one residence time", "two", "three")[t - 1], pos="right", size="footnotesize")
    for y, name, tau, ticks, unit in ((2.75, "sulfate", 4, (0, 4, 8, 12, 16), "days"), (1.75, "methane", 9.1, (0, 10, 20, 30), "years"), (0.75, "CFC-11", 52, (0, 50, 100, 150, 200), "years")):
        c.segment((3.0, y), (12.9, y), color=STUFF, width=0.9)
        words(c, 2.75, y, name, STUFF, pos="left")
        for t in ticks:
            u = p.at(t / tau, 0)[0]
            c.segment((u, y - 0.1), (u, y + 0.1), color=STUFF, width=0.8)
            words(c, u, y - 0.36, f"{t}" + (f" {unit}" if t == ticks[-1] else ""), size="footnotesize", tick=True)


def rising(t):
    """The source: from 10 to 50 units a year in forty years, then level."""
    return np.interp(t, (0, 40, 200), (10, 50, 50))


@figure("e2-01-source-steady-store-grows", size=(FULL, 3.3), kind="graph",
        alt="Two graphs with one scale of time from 0 to 120 years. Above, the source climbs from 10 to 50 in forty years and then stays. The loss, a broken line, runs below it and comes near to it only after about a hundred years. Below, the store climbs all the time, from 200 past 640 in year 40 to nearly 1000.")
def steady(c):
    page(c, FULL, 3.3)
    t, m = follow(rising, 200, 20, 120)
    top = Plot(c, (1.7, 5.0, 12.9, 7.6), (0, 120), (0, 58))
    low = Plot(c, (1.7, 1.15, 12.9, 4.1), (0, 120), (0, 1100))
    top.axes((), (0, 25, 50), "", "flow in units a year")
    low.axes((0, 20, 40, 60, 80, 100, 120), (0, 500, 1000), "time in years", "store in units")
    k = slice(None, None, 40)
    top.points(t[k], rising(t[k]), STUFF, 1.8)
    top.points(t[k], m[k] / 20, GREY, 1.5, "densely dashed")
    low.points(t[k], m[k], COMPUTED, 1.8)
    c.segment(low.at(40, 0), top.at(40, 55), color=GREY, width=0.8, dash="dashed")
    top.text(21, 39, "source", STUFF, pos="left")
    top.text(50, 28, "loss", pos="right")
    low.text(41.5, 340, "here the source stops growing,", pos="right")
    low.text(41.5, 175, "and the store does not notice it", pos="right")


@figure("e2-01-error-store-follows-flow", size=(FULL, 2.6), kind="graph",
        alt="Left: the source climbs for forty years and then stays level. Right: two curves of the store. One bends at year 40 and stays level like the source, and it is struck out with a red cross. The other climbs on and levels off slowly.")
def wrong(c):
    page(c, FULL, 2.6)
    t, m = follow(rising, 200, 20, 120)
    k = slice(None, None, 40)
    a = Plot(c, (0.9, 1.15, 5.6, 5.6), (0, 120), (0, 58))
    b = Plot(c, (7.6, 1.15, 13.0, 5.6), (0, 120), (0, 1100))
    a.axes((0, 40, 80, 120), (0, 25, 50), "time in years", "source")
    b.axes((0, 40, 80, 120), (0, 500, 1000), "time in years", "store")
    a.points(t[k], rising(t[k]), STUFF, 1.8)
    b.points(t[k], m[k], COMPUTED, 1.9)
    at40 = float(np.interp(40, t, m))
    b.points([0, 40, 120], [200, at40, at40], GREY, 1.4, "dashed")
    x, y = b.at(86, at40)
    for s in (-1, 1):
        c.segment((x - 0.28, y - 0.28 * s), (x + 0.28, y + 0.28 * s), color="#B91C1C", width=2.2)
    b.text(74, 500, "wrong: a copy", pos="center")
    b.text(74, 405, "of the source", pos="center")
    b.text(60, 1010, "right", COMPUTED, pos="center")
