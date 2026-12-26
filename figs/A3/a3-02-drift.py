"""A3, Chapter 2, Section 4: drift, and how a second blank or a second beam catches it."""

from _a3_02 import (
    ANALYTE,
    BLANK,
    DISTURB,
    FINE,
    FULL,
    GREY,
    INK,
    PART,
    Plot,
    best,
    card,
    cross,
    error,
    figure,
    floor,
    hook,
    math,
    model,
    neighbours,
    np,
    page,
    tint,
    white,
    words,
)


@figure("a3-02-lamp-in-the-morning", size=(FULL, 2.3), kind="graph",
        alt="A curve rises from 92 percent at the start, first fast and then more and more slowly, and is at 99.6 percent after half an hour. The first half hour is shaded grey, and in it stands: do not measure yet. After it the curve is nearly level.")
def morning(c):
    page(c, FULL, 2.3)
    p = Plot(c, (1.3, 1.15, 13.0, 5.1), (0, 60), (91, 101))
    p.axes(range(0, 61, 10), (92, 94, 96, 98, 100), "minutes since the lamp was switched on", "light, percent")
    p.room(0, 30)
    t = np.linspace(0, 60, 120)
    y = 100 * (1 - 0.08 * np.exp(-t / 10))
    assert abs(y[0] - 92) < 1e-9 and abs(100 * (1 - 0.08 * math.exp(-3)) - 99.6) < 0.01
    p.level(100)
    p.points(t, y, DISTURB, 2.4)
    p.text(18, 93.6, "do not measure yet")
    p.text(45, 93.6, "now a blank, and begin")
    model(c, 13.2, 5.5)


@figure("a3-02-two-errors-cross", size=(FULL, 2.8), kind="graph",
        alt="Three curves over the number of readings from 1 to 100. A blue one, the noise of the mean, falls from 0.5. An orange broken line, the drift, rises from zero to 1. They cross near 14 readings. The dark curve above both, the error, falls first and then rises and has its lowest point, marked with a dot, at eleven readings and 0.19.")
def stop(c):
    page(c, FULL, 2.8)
    p = Plot(c, (1.2, 1.2, 12.9, 6.0), (0, 100), (0, 1.05))
    p.axes((1, 20, 40, 60, 80, 100), (0, 0.25, 0.5, 0.75, 1), "readings $n$", "error of the mean")
    n = np.linspace(1, 100, 300)
    p.points(n, 0.5 / np.sqrt(n), ANALYTE, 1.6)
    p.points(n, n * 0.02 / 2, DISTURB, 1.6, dash="dashed")
    p.points(n, error(n), INK, 2.4)
    b = best()
    assert abs(b - 10.77) < 0.01 and error(11) == min(error(k) for k in range(1, 101)) and round(float(error(11)), 2) == 0.19
    assert abs((2 * 0.5 / 0.02) ** (2 / 3) - 13.6) < 0.05
    p.dots((11,), (error(11),), 3.6, INK)
    p.upright(11, 0, error(11))
    p.text(5, 0.62, "best: 11 readings", pos="right")
    p.points((11, 11), (0.57, 0.24), BLANK, 0.8)
    p.text(52, 0.13, r"noise, $s/\sqrt{n}$", ANALYTE)
    p.text(66, 0.53, "drift, $nd/2$", DISTURB, pos="right")
    p.text(60, 0.73, "error", pos="left")


@figure("a3-02-blank-sample-blank", size=(FULL, 2.6), kind="graph",
        alt="A blank reads 20.0, then the sample reads 51.0, then the blank reads 24.0. A dashed line joins the two blanks and is at 22.0 under the sample. A long arrow from the level of the first blank up to the sample is called 31.0 and has a cross. A shorter one from the line between the blanks is called 29.0 and has a hook.")
def between(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.2, 0.95, 12.8, 5.9), (-0.25, 2.3), (0, 58))
    p.axes((), (0, 20, 40), "", "reading")
    p.points((0, 2), (20, 24), GREY, 1.4, dash="dashed")
    p.points((0, 0.86), (20, 20), GREY, 0.8, dash="dotted")
    assert abs(51 - (20 + 24) / 2 - 29) < 1e-9 and 51 - 20 == 31
    for x, y0, said, ink, sign, side in ((0.86, 20, "31.0", DISTURB, cross, "left"), (1.0, 22, "29.0", ANALYTE, hook, "right")):
        c.arrow(p.at(x, y0), p.at(x, 49.6), color=ink, width=1.8)
        at = p.at(x, 36)
        k = 1 if side == "right" else -1
        words(c, at[0] + 0.15 * k, at[1], said, ink, pos=side)
        sign(c, at[0] + 1.35 * k, at[1], 0.17)
    p.points((0.86, 1.0), (51, 51), GREY, 0.8, dash="dotted")
    p.dots((0, 2), (20, 24), 4.0, BLANK, hollow=True)
    p.dots((1,), (51,), 4.0, ANALYTE)
    p.text(0, 13.5, "blank, 20.0")
    p.text(2, 17.5, "blank, 24.0")
    p.text(1.06, 53, "sample, 51.0", ANALYTE, pos="right")
    p.text(1.0, 15.5, "22.0, halfway", GREY)
    words(c, 7.0, 0.5, "time")
    model(c, 13.2, 6.3)


@figure("a3-02-two-beams", size=(FULL, 2.8), kind="apparatus",
        alt="A lamp at the left sends light to a half mirror. One half goes straight on through a cup with the blue sample to a detector. The other half goes up, is turned by a mirror, and goes through a cup with the blank to a second detector. Both detectors lead to a box: divide one by the other. At the lamp stands: flickers in both ways.")
def beams(c):
    page(c, FULL, 2.8)
    low, high = 2.1, 5.1
    c.circle((1.0, low), 0.45, fill=tint(DISTURB, 0.55), color=INK, width=1.2)
    words(c, 1.0, 1.2, "lamp")
    words(c, 1.0, 0.78, "flickers", DISTURB, size=FINE)
    for path in (((1.5, low), (7.0, low)), ((3.4, low), (3.4, high), (7.0, high))):
        c.path(path, color=DISTURB, width=2.0)
    for y, ink, said in ((low, ANALYTE, "sample"), (high, BLANK, "blank")):
        c.rounded_rect(7.0, y - 0.62, 7.7, y + 0.62, 0.06, color=INK, width=1.2, fill=tint(ink, 0.65))
        words(c, 7.35, y - 0.95, said, ink)
        c.arrow((7.7, y), (9.35, y), color=DISTURB, width=2.0)
        card(c, 9.4, y - 0.5, 10.3, y + 0.5, INK, tint(PART["detector"], 0.85), width=1.1)
        words(c, 9.85, y - 0.95, "detector")
        c.path(((10.3, y), (11.6, y), (11.6, 4.15 if y == high else 3.05)), color=INK, width=1.0, arrow="->")
    for y in (low, high):
        c.segment((3.08, y - 0.32), (3.72, y + 0.32), color=INK, width=2.4 if y == high else 1.4)
    words(c, 3.4, 1.35, "half mirror")
    words(c, 3.1, 5.4, "mirror", pos="left")
    card(c, 10.7, 3.05, 13.3, 4.15, INK, width=1.1)
    words(c, 12.0, 3.78, r"$I_\mathrm{sample}$")
    c.segment((11.3, 3.6), (12.7, 3.6), color=INK, width=0.8)
    words(c, 12.0, 3.36, r"$I_\mathrm{blank}$")


@figure("a3-02-real-baseline", size=(FULL, 2.8), kind="graph",
        alt="Left, a real record from minute 12 to 15: a fine fur on slow waves of about half a minute that sink as a whole. Right, on axes in powers of two: the distance of neighbouring groups stays near 16 to 21 counts for groups of 1 to 8 readings and then rises to 35 at 16 and 65 at 32. A broken line falls from 16 to 3 and shows what the root law would give.")
def real(c):
    page(c, FULL, 2.8)
    t, y = floor()
    y = y - y.mean()
    top = math.ceil(max(abs(y)) / 50) * 50
    p = Plot(c, (1.35, 1.25, 7.0, 5.9), (12, 15), (-top, top))
    p.axes((12, 13, 14, 15), (-top, 0, top), "time, min", "counts, from the mean")
    p.points(t, y, ANALYTE, 0.9)
    n = (1, 2, 4, 8, 16, 32)
    d = [neighbours(y, k) for k in n]
    assert all(abs(a - b) < 0.06 for a, b in zip(d, (16.3, 16.7, 17.6, 21.3, 35.5, 65.3), strict=True)), d
    flat = y - np.polyval(np.polyfit(t, y, 1), t)
    assert round(neighbours(flat, 1)) == 16 and round(neighbours(flat, 16)) == 17
    q = Plot(c, (8.7, 1.25, 13.1, 5.9), (0.9, 36), (2.2, 90), logx=True, logy=True)
    q.axes(n, (3, 10, 30), "readings in a group", "neighbours are apart by", fx=lambda v: f"{v:g}", fy=lambda v: f"{v:g}")
    q.points(n, [d[0] / k**0.5 for k in n], GREY, 1.4, dash="dashed")
    q.points(n, d, ANALYTE, 1.4)
    q.dots(n, d, 2.6, ANALYTE)
    q.text(3.0, 4.6, "root law", GREY, pos="left")
    q.text(9, 48, "measured", ANALYTE, pos="left")


@figure("a3-02-check-a-chart", size=(FULL, 2.7), kind="graph",
        alt="Two graphs with the same scale, each with 60 readings of one blank in two hours. In instrument 1 the dots scatter widely around one level the whole time. In instrument 2 the dots form a thin line that climbs steadily from low to high.")
def chart(c):
    page(c, FULL, 2.7)
    t = np.arange(60) * 2.0
    one, two = 100 + white(61, 60, 3.0), 90 + 20 * t / 118 + white(62, 60, 0.7)
    assert abs(one.std() - 3) < 0.4 and abs(np.polyfit(t, one, 1)[0] * 118) < 1.5
    for j, y in enumerate((one, two)):
        x0 = 1.0 + 6.7 * j
        p = Plot(c, (x0, 1.15, x0 + 5.5, 5.4), (-3, 121), (86, 114))
        p.axes((0, 60, 120), (90, 100, 110), "time, min", "", grid=True)
        p.dots(t, y, 1.7, ANALYTE)
        words(c, x0 + 2.75, 5.95, rf"\textbf{{Instrument {j + 1}}}")


