"""P9, Chapter 2: the plots. A computed curve says model. Filled marks are measured, open rings are invented."""

from _p9_jab import BACK, BAD, DONE, FINE, FULL, GLOW, GREY, HEAT, INK, PALE, SPIN, TAU, K, Plot, bold, figure, math, np, page, power, rows, tint, words

COLOURS = "real"
PER = "$\\mathrm{s^{-1}}$"
SUM = sum(K.values())


def bar(c, x0, x1, y, w, color, k=0.45):
    c.polygon([(x0, y - w / 2), (x1, y - w / 2), (x1, y + w / 2), (x0, y + w / 2)], fill=tint(color, k), color=color, width=0.8)


@figure("p9-02-decay-with-three-ways", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four curves against the time in nanoseconds. The share of excited molecules falls from 1 and is 0.37 at 1.96 nanoseconds. Heat rises to 0.59, light to 0.39 and the other spin to 0.02. All four turn flat at the same time.")
def decay(c):
    """P9, Chapter 2, fig:jab-decay."""
    page(c, FULL, 2.7)
    p = Plot(c, (1.3, 1.1, 10.3, 6.1), (0, 10), (0, 1))
    p.axes(xticks=range(0, 11, 2), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xlabel="time after the flash, ns", ylabel="share of all molecules")
    p.curve(lambda t: np.exp(-t / TAU), color=INK, width=2.0)
    for k, hue in (("ic", HEAT), ("f", GLOW), ("isc", SPIN)):
        p.curve(lambda t, a=K[k] / SUM: a * (1 - np.exp(-t / TAU)), color=hue, width=2.0)
    p.upright(TAU, y1=math.exp(-1))
    p.level(math.exp(-1), b=TAU)
    p.text(2.15, 0.94, "still excited: 0.37 after 1.96 ns", pos="right")
    c.segment(p.at(2.1, 0.9), p.at(1.98, 0.42), color="muted", width=0.7)
    for y, s, hue in ((0.59, "heat, 0.59", HEAT), (0.39, "light, 0.39", GLOW), (0.045, "other spin, 0.02", SPIN)):
        words(c, 10.45, p.at(0, y)[1], s, pos="right", color=hue)
    words(c, 13.3, 6.4, "model", pos="left", color=GREY)


SETS = (("the dye of the example", 2, 0.1, 3), ("light twice as quick", 4, 0.1, 3), ("loss ten times as quick", 2, 0.1, 30), ("change of spin 50 times as quick", 2, 5, 3))


@figure("p9-02-shares-add-up", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Four bars of the same length, each cut into light, other spin and heat. The example has 0.39, 0.02 and 0.59 and lives 1.96 nanoseconds. Light twice as quick: 0.56, 0.01 and 0.42, 1.41 nanoseconds. Loss ten times as quick: 0.06, 0.003 and 0.93, 0.31 nanoseconds. A quick change of spin: 0.20, 0.50 and 0.30, 1.00 nanosecond.")
def shares(c):
    """P9, Chapter 2, fig:jab-shares-bars."""
    page(c, FULL, 3.0)
    x0, long = 0.3, 10.8
    words(c, 13.2, 7.2, "lifetime", pos="left")
    for n, (name, f, s, i) in enumerate(SETS):
        y, whole, x = 6.2 - 1.55 * n, f + s + i, x0
        words(c, x0, y + 0.55, name, pos="right")
        for k, hue in ((f, GLOW), (s, SPIN), (i, HEAT)):
            w = long * k / whole
            bar(c, x, x + w, y, 0.55, hue)
            if w > 1.0:
                words(c, x + w / 2, y, f"{k / whole:.2f}")
            elif w > 0.5:
                words(c, x + w / 2, y, f"{k / whole:.2f}", size=FINE)
            x += w
        words(c, 13.2, y, f"{10 / whole:.2f} ns", pos="left")
    for x, name, hue in ((0.3, "light", GLOW), (2.2, "other spin", SPIN), (5.0, "heat", HEAT)):
        bar(c, x, x + 0.4, 0.5, 0.3, hue)
        words(c, x + 0.55, 0.5, name, pos="right", color=hue)
    words(c, 13.2, 0.5, "model", pos="left", color=GREY)


def pairs(c, frame, top, names, data, ticks, label):
    """Two groups with a bar for light and a bar for loss."""
    p = Plot(c, frame, (0, len(names)), (0, top))
    p.axes(yticks=ticks, ylabel=label)
    for n, (name, two) in enumerate(zip(names, data, strict=True)):
        for j, (v, hue, s) in enumerate(((two[0], GLOW, "light"), (two[1], HEAT, "loss"))):
            a, b = p.at(n + 0.16 + 0.36 * j, 0), p.at(n + 0.46 + 0.36 * j, v)
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(hue, 0.45), color=hue, width=0.9)
            words(c, (a[0] + b[0]) / 2, a[1] - 0.3, s, color=hue)
        words(c, p.at(n + 0.49, 0)[0], frame[1] - 0.85, bold(name))
    return p


@figure("p9-02-same-speed-other-loss", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Bars for two proteins, in units of ten to the eighth per second. EGFP: light 2.3, loss 1.5. mTurquoise2: light 2.3, loss 0.18. The two bars for light are equally high.")
def same(c):
    """P9, Chapter 2, fig:jab-same-speed, from data/P9/glowing-proteins."""
    page(c, FULL, 2.6)
    five = {r["name"]: (float(r["yield"]), float(r["lifetime_ns"])) for r in rows("glowing-proteins", "extract", "five.csv")}
    names = ("EGFP", "mTurquoise2")
    data = [(10 * five[n][0] / five[n][1], 10 * (1 - five[n][0]) / five[n][1]) for n in names]
    p = pairs(c, (1.5, 1.4, 12.3, 5.7), 2.6, names, data, (0, 0.5, 1, 1.5, 2, 2.5), f"rate constant, $10^8$ {PER}")
    for n, (f, r) in enumerate(data):
        p.text(n + 0.31, f + 0.13, f"{f:.1f}", color=GLOW)
        p.text(n + 0.67, r + 0.13, f"{r:.1f}" if r > 1 else f"{r + 1e-9:.2f}", color=HEAT)


@figure("p9-02-check-which-dye", size=(0.95 * FULL, 2.4), aspect="auto", kind="graph",
        alt="Bars for two invented dyes, in units of ten to the eighth per second. Dye A: light 4, loss 1. Dye B: light 6, loss 6.")
def which(c):
    """P9, Chapter 2, fig:jab-check-dyes."""
    page(c, 0.95 * FULL, 2.4)
    pairs(c, (1.4, 1.4, 12.0, 5.2), 6.5, ("dye A", "dye B"), ((4, 1), (6, 6)), range(0, 7), f"rate constant, $10^8$ {PER}")


@figure("p9-02-table-b-as-a-plane", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="A plane with the rate constant of the light to the right, from ten to the fourth to ten to the ninth per second, and of the loss upward, from ten to the sixth to ten to the ninth. Slanted lines of equal yield for 0.01, 0.1, 0.5 and 0.9. EGFP, mVenus and mTurquoise2 stand at the same place to the right, mTurquoise2 lower. Quinine lies near the line 0.5, lower and to the left. The complex of ruthenium stands far to the left between 0.01 and 0.1.")
def plane(c):
    """P9, Chapter 2, fig:jab-plane, from data/P9/glowing-proteins."""
    page(c, FULL, 3.5)
    p = Plot(c, (1.5, 1.2, 12.6, 8.0), (4, 9), (6, 9))
    p.axes(xticks=range(4, 10), yticks=range(6, 10), fx=power, fy=power, xlabel=f"light, $k_\\mathrm{{f}}$ in {PER}", ylabel=f"loss, $k_\\mathrm{{nr}}$ in {PER}")
    for share in (0.01, 0.1, 0.5, 0.9):
        d = math.log10((1 - share) / share)                        # log k_nr - log k_f on the line
        a, b = max(4, 6 - d), min(9, 9 - d)
        c.segment(p.at(a, a + d), p.at(b, b + d), color="#9CA3AF", width=1.0, dash="dashed", layer=BACK)
        words(c, p.at(b, 0)[0], 8.25, f"{share:g}", color=GREY) if share < 0.6 else words(c, 12.7, p.at(0, b + d)[1], f"{share:g}", pos="right", color=GREY)
    words(c, 6.1, 8.25, "yield", color=GREY)
    place = {"quinine in acid": ("quinine", -0.12, 0, "left", 1.2), "EGFP": ("EGFP", -0.1, 0.12, "left", 0), "mTurquoise2": ("mTurquoise2", 0.0, -0.2, "center", 1.9), "mVenus": ("mVenus", 0.1, -0.04, "right", 0), "Ru(bpy)3 in water": ("complex of ruthenium", 0.1, 0.0, "right", 3.55)}
    for r in rows("glowing-proteins", "extract", "five.csv"):
        y, t = float(r["yield"]), float(r["lifetime_ns"]) * 1e-9
        u, v = math.log10(y / t), math.log10((1 - y) / t)
        name, dx, dy, side, wide = place[r["name"]]
        c.point(p.at(u, v), color=SPIN if "Ru" in r["name"] else GLOW, r=2.6)
        x, y0 = p.at(u + dx, v + dy)
        x -= {"left": wide, "center": wide / 2, "right": 0}[side]
        if wide:                                                   # white under a name that stands on a line
            c.polygon([(x - 0.05, y0 - 0.2), (x + wide, y0 - 0.2), (x + wide, y0 + 0.2), (x - 0.05, y0 + 0.2)], fill="white", color=None, layer=BACK)
        p.text(u + dx, v + dy, name, pos=side)


@figure("p9-02-small-gap-large-gap", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The loss without light against the gap in kilojoules per mole, on a scale of powers of ten. Filled dots for ordinary hydrogen fall from 7.3 times ten to the eighth at 144 to 1.1 at 161. Filled squares for heavy hydrogen lie about half as high, from 4 to 0.6.")
def gap(c):
    """P9, Chapter 2, fig:jab-gap, from data/P9/gap-and-loss. Gap = N_A h c / wavelength."""
    page(c, FULL, 2.9)
    p = Plot(c, (1.6, 1.2, 9.6, 6.4), (140, 165), (math.log10(0.4), 1))
    p.axes(xticks=range(140, 166, 5), yticks=[math.log10(v) for v in (0.5, 1, 2, 5, 10)], fy=lambda v: f"{10**v:g}", xlabel="gap between S$_1$ and S$_0$, kJ/mol", ylabel=f"loss without light, $10^8$ {PER}")
    data = rows("gap-and-loss", "extract", "dbt.csv")
    for h, hue in (("H", INK), ("D", DONE)):
        pts = [(119626.565638697 / float(r["glow_nm"]), math.log10(float(r["k_ic_1e8_per_s"]))) for r in data if r["hydrogen"] == h]
        for u, v in pts:
            x, y = p.at(u, v)
            if h == "H":
                c.point((x, y), color=hue, r=2.8)
            else:
                c.polygon([(x - 0.11, y - 0.11), (x + 0.11, y - 0.11), (x + 0.11, y + 0.11), (x - 0.11, y + 0.11)], fill=hue, color=hue, width=0.8)
        if h == "H":
            for (u, v), r in zip(pts, data, strict=False):
                p.text(u + 0.5, v + 0.06, r["liquid"], pos="right")
    c.point((10.6, 5.2), color=INK, r=2.8)
    words(c, 10.85, 5.2, "with H", pos="right")
    c.polygon([(10.49, 4.49), (10.71, 4.49), (10.71, 4.71), (10.49, 4.71)], fill=DONE, color=DONE, width=0.8)
    words(c, 10.85, 4.6, "with D", pos="right", color=DONE)


def boxes(name):
    return [(float(r["from_ns"]), float(r["to_ns"]), int(r[name])) for r in rows("fates-model", "extract", "counts.csv")]


@figure("p9-02-histogram-grows", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Three histograms of arrival times in boxes of half a nanosecond, with 50, 500 and 5000 invented photons. Each has the same falling curve. The first is ragged and has empty boxes, the second is close to the curve, the third follows it.")
def grows(c):
    """P9, Chapter 2, fig:jab-histogram, from data/P9/fates-model."""
    page(c, FULL, 2.4)
    for n, (name, many, step) in enumerate((("n50", 50, 5), ("n500", 500, 25), ("n5000", 5000, 250))):
        full = many * (1 - math.exp(-0.5 / 3))
        top = 1.5 * full if n == 0 else 1.25 * full
        x0 = 0.95 + 4.45 * n
        p = Plot(c, (x0, 1.15, x0 + 3.35, 4.9), (0, 12), (0, top))
        p.axes(xticks=(0, 4, 8, 12), yticks=[step * k for k in range(int(top / step) + 1)], xlabel="time, ns")
        for a, b, v in boxes(name):
            if a < 12 and v:
                q, r = p.at(a, 0), p.at(b, v)
                c.polygon([q, (r[0], q[1]), r, (q[0], r[1])], fill=tint(GLOW, 0.6), color=GLOW, width=0.5)
        p.curve(lambda t, m=many: m * (np.exp(-(t - 0.25) / 3) - np.exp(-(t + 0.25) / 3)), a=0.25, color=BAD, width=1.3)
        words(c, x0 + 1.67, 5.7, bold(f"{many} photons"))
        words(c, x0 - 0.8, 5.25, "in a box", pos="right", size=FINE)


@figure("p9-02-line-on-a-power-scale", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The counts of the 5000 photons on a scale of powers of ten against the time. Open rings follow a straight line from about 800 down to a few. Dashed lines show that the line falls to a tenth in 6.9 nanoseconds. After 12 nanoseconds the rings scatter.")
def line(c):
    """P9, Chapter 2, fig:jab-line-figure, from data/P9/fates-model."""
    page(c, FULL, 2.9)
    p = Plot(c, (1.6, 1.2, 12.9, 6.4), (0, 15), (0, 3))
    p.axes(xticks=range(0, 16, 5), yticks=range(4), fy=lambda v: f"{10**v:.0f}" if v < 4 else "", xlabel="time after the flash, ns", ylabel="photons in a box")
    start = math.log10(5000 * (1 - math.exp(-0.5 / 3)) * math.exp(0.25 / 3))
    slope = 1 / (3 * math.log(10))
    c.segment(p.at(0, start), p.at(15, start - 15 * slope), color=BAD, width=1.4)
    pts = [((a + b) / 2, math.log10(v)) for a, b, v in boxes("n5000") if v]
    p.dots([u for u, _ in pts], [v for _, v in pts], r=1.7, color=GLOW, hollow=True)
    a = 2.0
    b = a + 3 * math.log(10)
    ya, yb = start - a * slope, start - b * slope
    p.level(ya, a=a, b=b)
    p.upright(b, y0=yb, y1=ya)
    p.text((a + b) / 2 + 0.6, ya + 0.16, "6.9 ns")
    p.text(b + 0.3, (ya + yb) / 2, "a tenth", pos="right")
    words(c, 12.9, 6.1, "invented photons, true line", pos="left", color=GREY)


@figure("p9-02-check-lifetime-from-a-line", size=(0.95 * FULL, 2.7), aspect="auto", kind="graph",
        alt="Two straight lines on a scale of powers of ten, from the start to a hundredth of it. Line A reaches a tenth at 4.6 nanoseconds and a hundredth at 9.2. Line B reaches a tenth at 9.2 nanoseconds.")
def read(c):
    """P9, Chapter 2, fig:jab-check-line. Lifetimes 2.0 and 4.0 ns."""
    page(c, 0.95 * FULL, 2.7)
    p = Plot(c, (1.6, 1.2, 11.9, 6.0), (0, 14), (-2, 0))
    for x in range(15):
        c.segment(p.at(x, -2), p.at(x, 0), color=PALE, width=0.5)
    for y in (0, -1, -2):
        c.segment(p.at(0, y), p.at(14, y), color=GREY, width=0.6)
    p.axes(xticks=range(0, 15, 2), yticks=(0, -1, -2), fy=lambda v: ("1", "1/10", "1/100")[round(-v)], xlabel="time, ns", ylabel="glow, start = 1")
    for tau, hue, s in ((2.0, GLOW, "A"), (4.0, SPIN, "B")):
        end = min(14, 2 * tau * math.log(10))
        c.segment(p.at(0, 0), p.at(end, -end / tau / math.log(10)), color=hue, width=2.0)
        p.text(6.1 if s == "A" else 7.4, -6.1 / 2 / math.log(10) - 0.17 if s == "A" else -7.4 / 4 / math.log(10) + 0.17, bold(s), color=hue, size="large")


@figure("p9-02-problem-three-decays", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three plots of counts against time. A on a plain scale: a curve that falls from 1000 to about 370 at 3.5 nanoseconds. B on a scale of powers of ten: first steep, then a flatter line. C on a scale of powers of ten: a line that bends and becomes flat at 20.")
def three(c):
    """P9, Chapter 2, fig:jab-problem-decays. A 1000 exp(-t/3.5), B 800 exp(-t) + 200 exp(-t/5), C 1000 exp(-t/4) + 20."""
    page(c, FULL, 2.7)
    x0 = (1.15, 5.7, 10.1)
    p = Plot(c, (x0[0], 1.15, x0[0] + 3.1, 5.6), (0, 14), (0, 1000))
    for y in range(0, 1001, 100):
        c.segment(p.at(0, y), p.at(14, y), color=PALE, width=0.5)
    for x in range(15):
        c.segment(p.at(x, 0), p.at(x, 1000), color=PALE, width=0.5)
    p.axes(xticks=(0, 4, 8, 12), yticks=(0, 200, 400, 600, 800, 1000), xlabel="time, ns")
    p.curve(lambda t: 1000 * np.exp(-t / 3.5), color=GLOW, width=1.8)
    for n, (end, ticks, f, marks) in enumerate(((20, (0, 5, 10, 15, 20), lambda t: 800 * np.exp(-t) + 200 * np.exp(-t / 5), (0, 1, 2, 3, 5, 10, 15, 20)),
                                                (40, (0, 10, 20, 30, 40), lambda t: 1000 * np.exp(-t / 4) + 20, (0, 4, 8, 12, 16, 20, 24, 40)))):
        a = x0[n + 1]
        q = Plot(c, (a, 1.15, a + 3.1, 5.6), (0, end), (0, 3.02))
        for y in range(4):
            c.segment(q.at(0, y), q.at(end, y), color=PALE, width=0.6)
        q.axes(xticks=ticks, yticks=range(4), fy=lambda v: f"{10**v:.0f}", xlabel="time, ns")
        q.curve(lambda t, g=f: np.log10(g(t)), color=GLOW, width=1.4)
        t = np.array(marks, float)
        q.dots(t, np.minimum(np.log10(f(t)), 3.02), r=1.8, color=GLOW, hollow=True)
    for x, s in zip(x0, "ABC", strict=True):
        words(c, x + 1.55, 6.35, bold(s), size="large")
        words(c, x - 0.1, 5.95, "counts", pos="right", size=FINE)
