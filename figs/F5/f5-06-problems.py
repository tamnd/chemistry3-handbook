"""F5, Chapter 6: the figures of two problems, of one solution and of the summary."""

from _f5_06 import (BACK, CHOSEN, FINE, FULL, INK, LOST, RAW, ROOT2PI, STRUT, Plot, add, area, bell, card, figure, line, np, page, tailed, tint)

FLOOR = lambda t: 12 - 0.9 * np.asarray(t, float) + 0.05 * np.asarray(t, float) ** 2
PEAKS = ((3, 20, 0.3, 1.8, 4.2), (6, 8, 0.3, 4.8, 7.2), (10, 5, 0.4, 8.4, 11.6))
THREE = add(FLOOR, *[bell(h, m, s) for m, h, s, _, _ in PEAKS])
ZERO, TRUE = (38.50, 26.23, 30.75), (15.04, 6.02, 5.01)
assert all(abs(area(THREE, a, b) - z) < 0.006 and abs(h * s * ROOT2PI - t) < 0.006 for (_, h, s, a, b), z, t in zip(PEAKS, ZERO, TRUE, strict=True))


@figure("f5-06-problem-three-peaks", size=(FULL, 2.6), kind="graph",
        alt="A record from 0 to 14 minutes with peaks at 3, 6 and 10 minutes, the first the highest. The floor falls from 12 millivolts to 8 and climbs again to 9.2. Four quiet places beside the peaks are shaded.")
def problem_three(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.2, 1.15, 13.1, 6.0), (0, 14), (0, 32))
    for a, b in ((0, 1.8), (4.2, 4.8), (7.2, 8.4), (11.6, 14)):
        p.c.polygon([p.at(a, 0), p.at(b, 0), p.at(b, 32), p.at(a, 32)], color=None, fill=tint(CHOSEN, 0.88), layer=BACK)
    p.curve(THREE, width=1.5, n=700)
    p.axes((0, 2, 4, 6, 8, 10, 12, 14), (0, 10, 20, 30), "time in min", "signal in mV", grid=True)
    for k, (m, h, _, _, _) in enumerate(PEAKS):
        p.text(m, float(FLOOR(m)) + h + 1.8 if k else 30.8, str(k + 1), pos="center" if k else "right")
    p.text(12.8, 28.5, "quiet", CHOSEN)


@figure("f5-06-problem-two-people", size=(FULL, 2.4), kind="graph",
        alt="Left: one peak on a slightly climbing record with two floors. Ann's floor goes from foot to foot, Bo's is level and lower. Right: the five areas of Ann lie close together near 41, the five of Bo close together near 48.")
def problem_two(c):
    page(c, FULL, 2.4)
    base = line(0, 3, 12, 5.3)
    f = add(base, bell(20, 6, 0.8175))
    p = Plot(c, (0.6, 1.15, 6.5, 5.5), (0, 12), (0, 27))
    ann, bo = area(f, 3, 9, base), area(f, 3, 9, lambda t: 0 * t + float(base(3)))
    assert abs(ann - 41.0) < 0.1 and bo - ann > 3, (ann, bo)
    low = float((area(f, 3, 9) - 47.9) / 6)
    p.fill(f, lambda t: 0 * t + low, 3, 9, LOST, 0.7)
    p.fill(f, base, 3, 9, CHOSEN, 0.8)
    p.curve(f, width=1.5)
    p.curve(base, 3, 9, color=CHOSEN, width=1.8, n=2)
    p.level(low, 3, 9, color=LOST, width=1.8)
    p.axes(xlabel="time", ylabel="signal")
    p.show("Ann", (10.6, 9.5), 8.6, float(base(8.6)) + 0.1, pos="above", color=CHOSEN)
    p.show("Bo", (10.6, 1.7), 9.0, low, pos="right", color=LOST)
    q = Plot(c, (8.1, 1.15, 13.0, 5.5), (0.5, 5.5), (38, 50))
    q.dots(range(1, 6), (41.1, 40.8, 41.0, 41.2, 40.9), r=2.6, color=CHOSEN)
    q.dots(range(1, 6), (47.9, 48.1, 47.7, 47.8, 48.0), r=2.6, color=LOST)
    q.axes((1, 2, 3, 4, 5), (38, 40, 42, 44, 46, 48, 50), "record", "area in mV min", grid=True)
    q.text(3, 42.4, "Ann", CHOSEN)
    q.text(3, 46.5, "Bo", LOST)


@figure("f5-06-answer-three-peaks", size=(FULL, 3.0), kind="graph",
        alt="Above: the record with a straight blue piece under each peak, close to the dashed true floor, and one orange line from end to end that lies far above it in the middle. Below, bars for each peak: true 15.04, 6.02 and 5.01; pieces "
            "14.93, 5.90 and 4.73; one line 11.14, 0.31 and minus 1.25.")
def answer_three(c):
    page(c, FULL, 3.0)
    p = Plot(c, (0.9, 4.0, 8.0, 7.2), (0, 14), (0, 32))
    one = line(0, 12, 14, 9.2)
    p.curve(THREE, width=1.2, n=700)
    p.curve(FLOOR, color=RAW, width=1.0, dash="dashed")
    p.curve(one, color=LOST, width=1.4, n=2)
    pieces, single = [], []
    for _, _, _, a, b in PEAKS:
        g = line(a, float(FLOOR(a)), b, float(FLOOR(b)))
        p.curve(g, a, b, color=CHOSEN, width=2.0, n=2)
        pieces.append(area(THREE, a, b, g))
        single.append(area(THREE, a, b, one))
    p.axes((0, 7, 14), (0, 20), "time in min", "signal in mV")
    c.text((8.6, 6.7), STRUT + "true floor", pos="right", gap=0, color=RAW)
    c.text((8.6, 6.1), STRUT + "straight pieces", pos="right", gap=0, color=CHOSEN)
    c.text((8.6, 5.5), STRUT + "one line from end to end", pos="right", gap=0, color=LOST)
    said = (14.93, 5.90, 4.73, 11.14, 0.31, -1.25)                               # from the rounded numbers of the table
    assert all(abs(u - v) < 0.012 for u, v in zip([*pieces, *single], said, strict=True)), (pieces, single)
    q = Plot(c, (0.9, 0.55, 13.0, 2.9), (0, 12), (-2, 16))
    q.level(0, 0, 12, color=INK, width=0.8)
    for k in range(3):
        for j, (v, col) in enumerate(((TRUE[k], RAW), (said[k], CHOSEN), (said[k + 3], LOST))):
            u = 0.6 + 4 * k + 1.0 * j
            q.c.polygon([q.at(u, 0), q.at(u + 0.72, 0), q.at(u + 0.72, v), q.at(u, v)], color=None, fill=col)
            words = f"{v + 1e-9:.2f}" if v > 0 else "$-$" + f"{-v:.2f}"
            q.text(u + 0.36, max(v, 0) + 1.7, words, col, size=FINE)
        c.text(q.at(2.0 + 4 * k - 0.15, -3.6), STRUT + f"peak {k + 1}")


@figure("f5-06-summary-peaks", size=(FULL, 2.6), kind="graph",
        alt="A peak on a sloping floor with a small neighbour behind it. Marked are the two limits, the floor and the cut at the valley. Beside it a label with five lines: limits, floor, cut, readings, second floor.")
def summary(c):
    page(c, FULL, 2.6)
    base = line(0, 2.5, 14, 4.5)
    f = add(base, bell(20, 5, 0.9), bell(6, 9.2, 0.9))
    x = np.linspace(5, 9.2, 4001)
    v = float(x[int(np.argmin(f(x)))])
    p = Plot(c, (0.6, 0.95, 8.1, 6.0), (0, 14), (0, 28))
    p.fill(f, base, 1.6, v, CHOSEN, 0.78)
    p.curve(f, width=1.6)
    p.curve(base, 0.8, 13, color=CHOSEN, width=1.6, n=2)
    p.upright(1.6, 0, 9, width=1.6)
    p.upright(v, 0, 9, width=1.6)
    t = np.arange(1.6, v, 0.45)
    p.dots(t, f(t), r=1.4)
    p.axes(xlabel="time", ylabel="signal")
    p.text(1.6, 10.4, "1", CHOSEN)
    p.text(12.2, 6.2, "2", CHOSEN)
    p.text(v, 10.4, "3", CHOSEN)
    p.text(3.0, 17.5, "4")
    card(c, 8.6, 1.0, 13.3, 6.1, color=CHOSEN)
    for k, (n, words) in enumerate((("1", "limits: from, to"), ("2", "floor: how it was drawn"), ("3", "cut: at the valley"), ("4", "readings on the peak"), ("5", "area with a second"))):
        y = 5.55 - 0.78 * k
        c.text((9.0, y), STRUT + n, color=INK if n in "45" else CHOSEN)
        c.text((9.4, y), STRUT + words, pos="right", gap=0)
    c.text((9.4, 1.95), STRUT + "fair floor", pos="right", gap=0)
