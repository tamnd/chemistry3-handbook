"""F5, Chapter 6, Section 4: where a tail comes from, how it is measured, and what it does to the top, the height and the area."""

from _f5_06 import (BACK, CHOSEN, FINE, FULL, INK, LOST, RAW, ROOT2PI, STRUT, Plot, area, bell, figure, halves, math, np, page, pct, tailed, tint)


@figure("f5-06-where-a-tail-comes-from", size=(FULL, 2.65), kind="particles",
        alt="Three pictures of one column that lies on its side, at three times. Six molecules start together at the left. In the middle picture one of them sits in a hollow of a grain while the others go on. In the last picture five leave "
            "at the right in a bunch, and the sixth is far behind.")
def comes_from(c):
    page(c, FULL, 2.65)
    rng = np.random.default_rng(64)
    x0, x1, r = 2.2, 13.0, 0.31
    grains = [(x0 + 0.55 + 0.945 * i + (0.18 if side else -0.05) * rng.uniform(0.6, 1), side) for i in range(11) for side in (0, 1)]
    sticky = 7                                                                  # the lower grain that holds a molecule
    held = grains[2 * (sticky // 2)][0]
    frames = (("start", [(-0.1 + dx, dy) for dx, dy in ((0, 0.0), (0.24, 0.12), (0.26, -0.12), (0.5, 0.05), (0.56, -0.13), (0.78, 0.1))], None),
              ("later", [(6.4 + dx, dy) for dx, dy in ((0, 0.04), (0.33, 0.12), (0.4, -0.13), (0.72, 0.0), (1.05, 0.08))], True),
              ("at the end", [(9.3 + dx, dy) for dx, dy in ((0, 0.0), (0.3, 0.13), (0.38, -0.12), (0.72, 0.04), (1.0, -0.06))], False))
    for k, (words, places, stays) in enumerate(frames):
        y = 5.75 - 2.0 * k
        c.text((0.1, y), STRUT + words, pos="right", gap=0)
        c.polygon([(x0, y - 0.88), (x1, y - 0.88), (x1, y + 0.88), (x0, y + 0.88)], color=None, fill=tint(RAW, 0.93), layer=BACK)
        for (gx, side) in grains:
            c.circle((gx, y + (0.56 if side else -0.56)), r, color=RAW, width=0.8, fill=tint(RAW, 0.7))
        c.segment((x0, y - 0.88), (x1, y - 0.88), color=INK, width=1.0)
        c.segment((x0, y + 0.88), (x1, y + 0.88), color=INK, width=1.0)
        c.circle((held, y - 0.34), 0.15, color=LOST, width=1.3, fill="white")   # the hollow that holds
        for dx, dy in places:
            c.point((x0 + 0.35 + dx, y + dy), color=CHOSEN, r=3.0)
        if stays:
            c.point((held, y - 0.31), color=LOST, r=3.0)
            c.text((held + 0.25, y), STRUT + "held", pos="right", gap=0, color=LOST, size=FINE)
        elif stays is False:
            c.point((x0 + 6.0, y), color=LOST, r=3.0)
            c.text((x0 + 6.2, y), STRUT + "late", pos="right", gap=0, color=LOST, size=FINE)
    c.arrow((x0 + 3.9, 0.45), (x0 + 6.9, 0.45), color=INK, width=1.1)
    c.text((x0 + 3.7, 0.45), STRUT + "the liquid flows", pos="left", gap=0)


@figure("f5-06-front-and-back", size=(FULL, 2.4), kind="graph",
        alt="A peak with a tail. A level blue line at a tenth of the height goes from its front flank to its tail. A vertical line from the top divides it into a in front and b behind. The piece b is 2.06 times as long as a.")
def front_back(c):
    page(c, FULL, 2.4)
    f = tailed(100, 0, 1, 2)
    t, h, a, b = halves(f, -8, 40)
    assert abs((b - t) / (t - a) - 2.0556) < 0.002 and abs(h - 23.76) < 0.01
    p = Plot(c, (0.6, 0.75, 12.9, 5.75), (-3.5, 13), (0, 25.5))
    p.fill(f, None, -3.5, 13, RAW, 0.86)
    p.curve(f, width=1.5)
    p.upright(t, 0, h, color=RAW, width=1.1, dash="dashed")
    p.level(h / 10, a, t, width=2.4)
    p.level(h / 10, t, b, color=LOST, width=2.4)
    p.axes(xlabel="time", left=False)
    p.text((a + t) / 2, h / 10 + 1.5, "$a$", CHOSEN)
    p.text((b + t) / 2, h / 10 + 1.5, "$b$", LOST)
    p.text(b + 0.3, h / 10 + 1.4, "a tenth of the height", pos="right")
    p.show("the top", (4.6, 23.0), t + 0.15, h, pos="right")
    p.text(5.2, 14.5, r"asymmetry $= b/a =$ " + f"{b - t:.2f} / {t - a:.2f} = {(b - t) / (t - a):.2f}", pos="right")


@figure("f5-06-grow-a-tail", size=(FULL, 2.4), kind="graph",
        alt="A dashed bell and a peak with a tail of the same area, with tau equal to sigma. The top of the peak is lower, 31.3 in place of 39.9, and comes 0.70 sigma later. It lies on the back flank of the dashed bell.")
def grow(c):
    page(c, FULL, 2.4)
    f = tailed(100, 0, 1, 1)
    t, h, a, b = halves(f, -8, 30)
    assert abs(t - 0.70) < 0.005 and abs(h - 31.28) < 0.01 and abs((b - t) / (t - a) - 1.36) < 0.005 and abs(area(f, -8, 40) - 100) < 0.01
    p = Plot(c, (1.1, 1.15, 8.9, 5.5), (-4, 10), (0, 43))
    p.fill(f, None, -4, 10, CHOSEN, 0.82)
    p.curve(bell(100 / ROOT2PI), color=RAW, width=1.2, dash="dashed")
    p.curve(f, width=1.6)
    p.dots((t,), (h,), r=2.6, color=CHOSEN)
    p.axes((-4, -2, 0, 2, 4, 6, 8, 10), (0, 20, 40), r"time in $\sigma$", "signal")
    for k, (words, value) in enumerate((("top at", f"{t:.2f}"), ("height", f"{h:.1f}"), ("asymmetry", f"{(b - t) / (t - a):.2f}"), ("area", "100.0"))):
        c.text((9.5, 4.9 - 0.62 * k), STRUT + words, pos="right", gap=0)
        c.text((12.8, 4.9 - 0.62 * k), STRUT + value, pos="left", gap=0)
    c.text((9.5, 2.0), STRUT + r"$\tau = \sigma$", pos="right", gap=0, color=CHOSEN)


@figure("f5-06-top-moves", size=(FULL, 2.5), kind="graph",
        alt="Left: the place of the top against tau. It climbs from 0 to 1.21 sigma at tau 3, fast at first and then slower. Right: four peaks with tau 0.5, 1, 2 and 3. Their tops, marked with dots, all lie on the falling flank of the "
            "dashed bell without a tail.")
def moves(c):
    page(c, FULL, 2.5)
    tau = np.linspace(0.08, 3.2, 40)
    top = [halves(tailed(100, 0, 1, float(t)), -3, 8, n=20000)[0] for t in tau]
    p = Plot(c, (1.1, 1.15, 6.0, 5.6), (0, 3.2), (0, 1.4))
    p.points([0, *tau], [0, *top], width=1.6)
    marks = ((0.5, 0.43), (1, 0.70), (2, 1.02), (3, 1.21))
    p.dots([a for a, _ in marks], [b for _, b in marks], r=2.4, color=CHOSEN)
    p.axes((0, 1, 2, 3), (0, 0.5, 1), r"length of the tail, $\tau$ in $\sigma$", r"top comes later by, in $\sigma$")
    q = Plot(c, (7.9, 1.15, 13.1, 5.6), (-3, 7), (0, 42))
    old = bell(100 / ROOT2PI)
    q.curve(old, color=RAW, width=1.4, dash="dashed")
    for t, place in marks:
        f = tailed(100, 0, 1, t)
        a, h, _, _ = halves(f, -3, 8)
        assert abs(a - place) < 0.006 and abs(h - float(old(a))) < 0.02
        q.curve(f, width=0.9)
        q.dots((a,), (h,), r=2.4, color=CHOSEN)
    q.axes((-2, 0, 2, 4, 6), (0, 20, 40), r"time in $\sigma$", "signal")
    q.show("no tail", (2.6, 37), 0.55, float(old(0.55)), pos="right")


@figure("f5-06-height-or-area", size=(FULL, 2.55), kind="graph",
        alt="Five peaks side by side, each wider and lower than the one before. The widths are 1, 1.25, 1.5, 2 and 2.5. The heights are 39.9, 31.9, 26.6, 19.9 and 16.0. The area is 100 for each.")
def height_area(c):
    page(c, FULL, 2.55)
    widths, x, tops = (1, 1.25, 1.5, 2, 2.5), 0.0, []
    for w in widths:
        x += 3.0 * w
        tops.append(x)
        x += 3.0 * w
    p = Plot(c, (0.6, 1.9, 13.2, 5.6), (0, x), (0, 42))
    for w, t in zip(widths, tops, strict=True):
        h = 100 / (w * ROOT2PI)
        p.fill(bell(h, t, w), None, t - 3 * w, t + 3 * w, CHOSEN, 0.8)
        p.curve(bell(h, t, w), t - 3 * w, t + 3 * w, width=1.4)
        p.text(t, h + 2.6, f"{h:.1f}")
        u = p.at(t, 0)[0]
        c.text((u, 1.5), STRUT + f"{w:g}")
        c.text((u, 0.85), STRUT + "100", color=CHOSEN)
    p.axes(left=False)
    c.text((0.1, 6.0), STRUT + "height", pos="right", gap=0)
    c.text((0.1, 1.5), STRUT + "width", pos="right", gap=0)
    c.text((0.1, 0.85), STRUT + "area", pos="right", gap=0, color=CHOSEN)


@figure("f5-06-check-tail", size=(FULL, 2.6), kind="graph",
        alt="A peak with a tail on squared paper, ten squares high. A level line one square above the ground is cut by the flanks 1.8 squares in front of the top and 3.1 squares behind it.")
def check(c):
    page(c, FULL, 2.6)
    f = tailed(1, 0, 1, 1.5)
    t, h, a, b = halves(f, -8, 30)
    k = 1.8 / (t - a)                                                            # squares for one sigma, so that the front is 1.8 squares
    assert abs((b - t) * k - 3.1) < 0.05 and abs((b - t) / (t - a) - 1.7) < 0.04, ((b - t) * k)
    g = lambda s: 10 * f(np.asarray(s, float) / k + t) / h
    side = 0.55
    x0, y0 = 1.5, 0.45
    p = Plot(c, (x0, y0, x0 + 19 * side, y0 + 10.6 * side), (-5, 14), (0, 10.6))
    for n in range(20):
        c.segment((x0 + n * side, y0), (x0 + n * side, y0 + 10.6 * side), color="light", width=0.5, layer=BACK)
    for n in range(11):
        c.segment((x0, y0 + n * side), (x0 + 19 * side, y0 + n * side), color="light", width=0.5, layer=BACK)
    p.curve(g, width=1.6, n=400)
    p.upright(0, 0, 10, color=RAW, width=1.0, dash="dashed")
    p.level(1, -1.8, (b - t) * k, width=2.2)
    p.axes(left=False)
    p.show("a tenth of the height", (6.2, 3.4), 2.3, 1.05, pos="right", color=CHOSEN)
