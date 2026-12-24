"""F5, Chapter 6, Section 2: floors under a peak, drawn, continued, measured, and found from quiet places."""

from _f5_06 import (BACK, CHOSEN, FINE, FULL, INK, LARGE_ONE, LOST, RAW, SMALL_ONE, STRUT, Plot, add, area, bell, figure, inside, letter, level, line, math, np, number, page,
                    pct, record, tailed, tint)

SIGNAL = add(LARGE_ONE, SMALL_ONE)


@figure("f5-06-kinds-of-floor", size=(FULL, 1.8), kind="graph",
        alt="Four records with one peak each, and the true floor as a dashed line under it: level, sloping, bent, and the falling tail of a large neighbour.")
def kinds(c):
    page(c, FULL, 1.8)
    peak = bell(5, 5, 0.75)
    floors = (("level", level(1.5)), ("sloping", lambda x: 0.7 + 0.24 * x), ("bent", lambda x: 1.0 + 0.09 * (x - 6.5) ** 2), ("tail of a neighbour", tailed(23, 0.2, 0.35, 2.4)))
    for k, (words, floor) in enumerate(floors):
        x = 0.15 + 3.35 * k
        p = Plot(c, (x, 0.95, x + 3.0, 4.6), (0, 10), (0, 8.5))
        p.fill(add(floor, peak), floor, 2.2, 7.8, RAW, 0.8)
        p.curve(add(floor, peak))
        p.curve(floor, color=RAW, width=1.3, dash="dashed")
        p.axes(xlabel="", left=False)
        c.text((x + 1.5, 0.5), STRUT + words)


CLIMB = line(0, 4, 30, 10)


@figure("f5-06-drag-the-floor", size=(FULL, 2.5), kind="graph",
        alt="A peak of 40 millivolts on a floor that climbs from 4 to 10 millivolts in 30 seconds, dashed. A level blue floor at 4 millivolts lies under it. Between the two floors is an orange triangle of 90 millivolt seconds. "
            "The area above the blue floor is 390.8, the true one 300.8.")
def drag(c):
    page(c, FULL, 2.5)
    f = add(CLIMB, bell(40, 15, 3))
    assert abs(area(f, 0, 30, level(4)) - 390.8) < 0.05 and abs(area(f, 0, 30, CLIMB) - 300.8) < 0.05
    p = Plot(c, (1.2, 1.15, 9.1, 5.7), (0, 30), (0, 52))
    p.fill(f, CLIMB, 0, 30, CHOSEN, 0.78)
    p.fill(CLIMB, level(4), 0, 30, LOST, 0.55, n=2)
    p.curve(f)
    p.curve(CLIMB, color=RAW, width=1.3, dash="dashed", n=2)
    p.level(4, 0, 30, width=2.0)
    p.dots((0, 30), (4, 4), r=2.6, color=CHOSEN)
    p.axes((0, 10, 20, 30), (0, 10, 20, 30, 40, 50), "time in s", "signal in mV")
    for y, words, value, col in ((4.9, "above the blue floor", "390.8 mV s", CHOSEN), (3.4, "the triangle, too much", "90.0 mV s", LOST), (1.9, "above the dashed floor", "300.8 mV s", INK)):
        c.text((9.6, y), STRUT + words, pos="right", gap=0, color=col)
        c.text((9.6, y - 0.5), STRUT + value, pos="right", gap=0, color=col)


@figure("f5-06-foot-to-foot", size=(FULL, 2.4), kind="graph",
        alt="A bell with two feet at 2 sigma before and behind the top, at 13.5 percent of the height. The straight line between them cuts a blue rectangle off, 21.6 percent of the area. Outside the feet two orange corners are lost, "
            "2.3 percent each. 73.9 percent remain.")
def feet(c):
    page(c, FULL, 2.4)
    f, foot = bell(), math.exp(-2)
    left = inside(-2, 2) - 100 * 4 * foot / math.sqrt(2 * math.pi)
    assert abs(left - 73.9) < 0.05
    p = Plot(c, (0.6, 1.15, 12.9, 5.8), (-4.2, 4.2), (0, 1.06))
    p.fill(f, level(foot), -2, 2, RAW, 0.8)
    p.fill(level(foot), None, -2, 2, CHOSEN, 0.55, n=2)
    p.fill(f, None, -4.2, -2, LOST, 0.45)
    p.fill(f, None, 2, 4.2, LOST, 0.45)
    p.curve(f)
    p.level(foot, -2, 2, width=2.0)
    p.dots((-2, 2), (foot, foot), r=2.6, color=CHOSEN)
    p.axes((-4, -3, -2, -1, 0, 1, 2, 3, 4), (), r"distance from the top, in $\sigma$", left=False)
    p.text(0, 0.5, "what remains: " + pct(left))
    p.text(0, foot / 2, "under the line: " + pct(inside(-2, 2) - left), CHOSEN)
    for s in (-1, 1):
        p.show("cut off: " + pct(inside(2, 20)), (3.3 * s, 0.36), 2.4 * s, 0.045, pos="above", color=LOST)
    p.show("straight floor", (-3.0, 0.66), -1.85, foot + 0.005, pos="above", color=CHOSEN)


STRAIGHT = line(9.2, SIGNAL(9.2), 10.8, SIGNAL(10.8))
assert abs(area(SIGNAL, 9.2, 10.8, STRAIGHT) - 0.41) < 0.005


@figure("f5-06-floor-on-a-tail", size=(FULL, 2.6), kind="graph",
        alt="The small peak on the tail from 9 to 11 minutes. A straight blue line from 2.00 millivolts at 9.2 minutes to 0.14 at 10.8 minutes cuts through the peak. Above it 0.41 is left. Between it and the tail, which hangs below, "
            "lie 0.59.")
def on_tail(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.2, 1.15, 13.1, 6.0), (9.0, 11.0), (0, 2.85))
    x = np.linspace(9.2, 10.8, 1601)
    top = x[SIGNAL(x) > STRAIGHT(x) + 1e-9]
    a, b = float(top[0]), float(top[-1])
    low = lambda t: np.minimum(SIGNAL(t), STRAIGHT(t))
    p.fill(SIGNAL, STRAIGHT, a, b, RAW, 0.65)
    p.fill(low, LARGE_ONE, 9.2, 10.8, CHOSEN, 0.7)
    p.fill(STRAIGHT, SIGNAL, 9.2, a, LOST, 0.6)
    p.fill(STRAIGHT, SIGNAL, b, 10.8, LOST, 0.6)
    p.curve(SIGNAL, width=1.5)
    p.curve(LARGE_ONE, 9.2, 11, color=RAW, width=1.3, dash="dashed")
    p.curve(STRAIGHT, 9.2, 10.8, color=CHOSEN, width=2.0, n=2)
    p.dots((9.2, 10.8), (SIGNAL(9.2), SIGNAL(10.8)), r=2.6, color=CHOSEN)
    p.axes((9.0, 9.2, 9.4, 9.6, 9.8, 10.0, 10.2, 10.4, 10.6, 10.8, 11.0), (0, 1, 2), "time in min", "signal in mV", fx="{:.1f}")
    p.show("0.41 is left", (10.55, 2.35), 10.05, 1.9, pos="right")
    p.show("the floor takes 0.59", (10.45, 1.75), 10.05, 0.8, pos="right", color=CHOSEN)
    p.show("the tail", (9.35, 0.55), 9.62, float(LARGE_ONE(9.62)) - 0.02, pos="below")
    p.text(9.24, 2.2, "2.00 mV", CHOSEN, "right", size=FINE)
    p.text(10.8, 0.36, "0.14 mV", CHOSEN, "center", size=FINE)


@figure("f5-06-negative-area", size=(FULL, 2.4), kind="graph",
        alt="The same record with a small peak of a tenth of the height, 0.2 millivolts. It is only a slight bump on the tail. The straight blue floor from 9.2 to 10.8 minutes lies above the signal nearly all the way, and the area is minus "
            "0.49 instead of 0.10.")
def negative(c):
    page(c, FULL, 2.4)
    f = add(LARGE_ONE, bell(0.2, 10, 0.2))
    g = line(9.2, f(9.2), 10.8, f(10.8))
    assert abs(area(f, 9.2, 10.8, g) + 0.49) < 0.005 and abs(area(f, 9.2, 10.8, LARGE_ONE) - 0.1) < 0.005
    p = Plot(c, (1.2, 1.15, 13.1, 5.5), (9.0, 11.0), (0, 2.85))
    p.fill(g, f, 9.2, 10.8, LOST, 0.6)
    p.fill(f, LARGE_ONE, 9.4, 10.6, RAW, 0.55)
    p.curve(f, width=1.5)
    p.curve(LARGE_ONE, 9.2, 11, color=RAW, width=1.1, dash="dashed")
    p.curve(g, 9.2, 10.8, color=CHOSEN, width=2.0, n=2)
    p.dots((9.2, 10.8), (f(9.2), f(10.8)), r=2.6, color=CHOSEN)
    p.axes((9.0, 9.2, 9.4, 9.6, 9.8, 10.0, 10.2, 10.4, 10.6, 10.8, 11.0), (0, 1, 2), "time in min", "signal in mV", fx="{:.1f}")
    p.show(r"signal below the floor: the sum is $-$0.49", (9.85, 2.2), 9.75, 1.15, pos="right", color=LOST)
    p.show("the small peak, 0.10", (9.55, 0.28), 9.88, 0.68, pos="left")


@figure("f5-06-run-without-sample", size=(FULL, 2.95), kind="graph",
        alt="Two measured records from 3 to 7 minutes under each other, on one scale. Both fall from the same long tail of the solvent. The upper one has a sharp peak of 130 thousand counts at 4.9 minutes, the lower one, the blank, has "
            "none.")
def without(c):
    page(c, FULL, 2.95)
    for y0, name, words in ((4.3, "standard-0.10", "0.1 mg/mL of the furan"), (1.15, "blank", "the blank, no furan")):
        x, y = record(name)
        k = (x >= 3) & (x <= 7)
        p = Plot(c, (1.35, y0, 13.1, y0 + 2.55), (3, 7), (-8, 160))
        p.c.path([p.at(u, v) for u, v in zip(x[k], np.minimum(y[k] / 1000, 160), strict=True)], color=INK, width=1.2)
        p.axes((3, 4, 5, 6, 7), (0, 50, 100, 150), "time in min" if y0 < 2 else "", "signal in thousands of counts" if y0 > 2 else "", grid=True)
        p.text(6.95, 130, words, pos="left")
        if name == "blank":
            p.show("the tail of the solvent", (4.25, 85), 3.62, float(np.interp(3.62, x, y)) / 1000 + 3, pos="right")


@figure("f5-06-floor-from-quiet-places", size=(FULL, 2.4), kind="graph",
        alt="A record with three peaks on a floor that drifts down and up again. Four quiet places without a peak are shaded. The mean of each is a blue dot, and a smooth blue curve goes through the four dots and under the peaks.")
def quiet(c):
    page(c, FULL, 2.4)
    rng = np.random.default_rng(606)
    floor = lambda t: 13 - 1.5 * t + 0.085 * t * t
    peaks = add(bell(22, 3.6, 0.35), bell(12, 7.0, 0.4), bell(17, 11.4, 0.5))
    t = np.arange(0, 16.001, 0.05)
    y = floor(t) + peaks(t) + rng.normal(0, 0.45, len(t))
    places = ((0.6, 1.9), (5.0, 5.6), (8.7, 9.4), (13.6, 15.2))
    mid = [(a + b) / 2 for a, b in places]
    mean = [float(y[(t >= a) & (t <= b)].mean()) for a, b in places]
    fit = np.poly1d(np.polyfit(mid, mean, 2))
    assert max(abs(fit(s) - floor(s)) for s in np.linspace(0, 16, 50)) < 0.9 and min(((t >= a) & (t <= b)).sum() for a, b in places) >= 10
    p = Plot(c, (1.2, 1.15, 13.1, 5.5), (0, 16), (0, 38))
    for k, (a, b) in enumerate(places):
        p.c.polygon([p.at(a, 0), p.at(b, 0), p.at(b, 38), p.at(a, 38)], color=None, fill=tint(CHOSEN, 0.88), layer=BACK)
        p.text((a + b) / 2, 34.5, str(k + 1), CHOSEN)
    p.points(t, y, width=0.8)
    p.curve(fit, color=CHOSEN, width=1.8)
    p.dots(mid, mean, r=2.8, color=CHOSEN)
    p.axes((0, 4, 8, 12, 16), (0, 10, 20, 30), "time in min", "signal in mV")
    p.show("four quiet places", (7.9, 29), 5.55, 29, pos="right", color=CHOSEN)


@figure("f5-06-error-draw-by-hand", size=(FULL, 2.4), kind="graph",
        alt="One peak at two scales, from 0 to 47 seconds. Left the frame is 100 high, and the peak seems to begin at 8 seconds. Right the frame is 10 high, the top is cut off, and the peak seems to begin at 4 seconds.")
def by_hand(c):
    page(c, FULL, 2.4)
    f = bell(95, 23.5, 5.5)
    for x, top, start, step in ((1.2, 100, 8, 50), (8.0, 10, 4, 5)):
        assert 0.016 < f(start) / top < 0.021
        p = Plot(c, (x, 1.15, x + 5.2, 5.4), (0, 47), (0, 1.08 * top))
        lid = lambda t, top=top: np.minimum(f(t), 1.06 * top)
        p.fill(lid, None, start, 47 - start, CHOSEN, 0.85)
        if top == 100:
            p.curve(f)
        else:
            edge = 5.5 * math.sqrt(2 * math.log(95 / 10.6))
            p.curve(f, 0, 23.5 - edge)
            p.curve(f, 23.5 + edge, 47)
        p.axes((0, 10, 20, 30, 40), (0, step, 2 * step), "time in s", "signal in mV")
        p.c.arrow(p.at(start, 0.27 * top), p.at(start, 0.035 * top), color=CHOSEN, width=1.4)
        p.text(start, 0.34 * top, f"{start} s", CHOSEN)


@figure("f5-06-check-floor", size=(FULL, 2.3), kind="graph",
        alt="A record that falls and flattens, with one peak. Three floors: A is a straight line that touches the peak on its two flanks. B is level, at the height of the record at the right end. C is a curve that runs through the quiet "
            "record on both sides.")
def check(c):
    page(c, FULL, 2.3)
    floor = lambda t: 4 + 14 * np.exp(-np.asarray(t, float) / 6)
    f = add(floor, bell(24, 10, 1.1))
    p = Plot(c, (0.6, 0.95, 12.8, 5.1), (0, 20), (0, 34))
    a = line(8.2, f(8.2), 11.8, f(11.8))
    p.curve(f, width=1.5)
    p.curve(a, 8.2, 11.8, color=CHOSEN, width=1.8, n=2)
    p.level(float(f(20)), 4, 16.5, color=LOST, width=1.6, dash="dotted")
    p.curve(floor, 4, 16.5, color="#0F6868", width=1.8, dash="dashed")
    p.axes(xlabel="time", ylabel="signal")
    p.show("A", (12.9, 17), 11.75, float(a(11.75)), pos="right", color=CHOSEN)
    p.show("C", (6.6, 13.5), 7.3, float(floor(7.3)) + 0.2, pos="above")
    p.show("B", (4.9, 1.6), 5.6, float(f(20)) - 0.2, pos="left")
