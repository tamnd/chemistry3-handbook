"""P8, Chapter 7: the graphs, from the open isotherms, from the open mercury curve, and computed."""

from _p8_07 import DOOR, LIQUID, block, coat, hole, pressure, spot, width
from _p8_gas import bet, nitrogen, rows
from _p8_seats import FILL, FULL, GREY, INK, OTHER, PRICE, PULL, SEAT, SOLID, Plot, figure, lines, math, np, page, tint, way, words

MERCURY = rows("mercury-porogram", "porogram.csv")


def mercury(branch):
    a = np.array([(float(r["pressure_MPa"]), float(r["specific_volume_mL_per_g"])) for r in MERCURY if r["branch"] == branch]).T
    return a[0], a[1]


def fold(f, xs, ups, downs, up=INK, down=PULL, width_=1.4):
    """Draw a way up and a way down. ups and downs are lists of (width, volume, x at which it is full)."""
    x = np.linspace(*xs, 900)
    f.points(x, sum(hole(x, *q) for q in downs), color=down, width=width_, dash="dashed")
    f.points(x, sum(hole(x, *q) for q in ups), color=up, width=width_)


@figure("p8-07-scale-of-holes", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A line of widths from 0.3 nanometres to 1 millimetre, each step a factor of ten, with three classes. Six holes are marked: a sieve, a room in a zeolite, silica gel, gaps between balls, "
            "paper and a sponge. Bars above show that nitrogen fills holes up to about 50 nanometres and mercury holes from 4 nanometres to 15 micrometres.")
def scale(c):
    """P8, Chapter 7, fig:por-scale."""
    page(c, FULL, 3.0)
    f = Plot(c, (0.5, 1.2, 13.2, 7.4), (-0.55, 6.15), (0, 1))
    for a, b, k, name, x in ((-0.55, math.log10(2), 0.72, "micro", -0.12), (math.log10(2), math.log10(50), 0.84, "meso", 1.0), (math.log10(50), 6.15, 0.93, "macro", 3.9)):
        f.room(a, b, SEAT, k)
        f.text(x, 0.94, name)
    f.axes(xticks=range(7), fx=lambda v: ("1 nm", "10 nm", "100 nm", "1 µm", "10 µm", "100 µm", "1 mm")[int(v)], left=False, xlabel="width of the hole")
    for d, name, y, pos in ((0.5, "door of a sieve", 0.315, "right"), (1.2, "room of a zeolite", 0.23, "right"), (2.4, "silica gel", 0.145, "right"),
                            (20, "gaps between balls of 13 nm", 0.06, "right"), (1e4, "paper", 0.06, "right"), (1e6, "sponge", 0.155, "left")):
        q = math.log10(d)
        c.point(f.at(q, y), color=INK, r=2.6)
        c.segment(f.at(q, 0), f.at(q, y), color=GREY, width=0.7)
        f.text(q + (0.1 if pos == "right" else -0.1), y, name, pos=pos)
    for a, b, y, ink, name, where in ((-0.55, math.log10(2), 0.80, SEAT, "", 0), (math.log10(2), math.log10(50), 0.67, PULL, "nitrogen as a liquid,", 1.8),
                                      (math.log10(3.7), math.log10(14800), 0.44, PRICE, "", 0)):
        p, q = f.at(a, y - 0.035), f.at(b, y + 0.035)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(ink, 0.35), color=ink, width=0.9, layer=FILL)
    f.text(0.4, 0.80, "nitrogen, held by all walls, $x$ below 0.01", pos="right")
    f.text(1.8, 0.67, "nitrogen as a liquid, $x$ from 0.2 to 0.96", pos="right")
    f.text(0.6, 0.54, "mercury, pushed in with 400 MPa (left) to 0.1 MPa (right)", pos="right")


@figure("p8-07-volume-or-area", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four squares drawn to one scale. Holes of 2 nanometres give 1000 square metres, 10 nanometres 200, 100 nanometres 20 and 10 micrometres 0.2 square metres, a dot.")
def area(c):
    """P8, Chapter 7, fig:por-volume-or-area."""
    page(c, FULL, 2.7)
    s = 4.6 / math.sqrt(1000)
    for x, d, a, name in ((0.5, 2, 1000, "2 nm"), (6.0, 10, 200, "10 nm"), (9.2, 100, 20, "100 nm"), (11.7, 1e4, 0.2, "10 µm")):
        assert abs(4 * 0.5e-6 / (d * 1e-9) - a) < 1e-6 * a
        w = s * math.sqrt(a)
        block(c, x, 1.35, x + w, 1.35 + w, fill=tint(SEAT, 0.7), edge=SEAT, width=1.3)
        m = x + max(w, 0.9) / 2 if d < 1e4 else x + w / 2
        words(c, m, 1.75 + w, f"{a:g} m²")
        words(c, m, 0.95, name)
    words(c, 6.8, 0.35, "width of the holes, always 0.50 mL in a gram", color=GREY)


@figure("p8-07-six-shapes", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Six small curves with numbers from one to six. One is a cliff and a flat line, two has a knee and a steep end, three bends upward, four has a knee and a step with a loop, five a step with a "
            "loop but no knee, and six goes up in stairs. A small drawing of the solid stands in each.")
def six(c):
    """P8, Chapter 7, fig:por-six-shapes."""
    page(c, FULL, 3.6)
    x = np.linspace(0.0005, 0.985, 700)

    def s(u, m, w):
        return 1 / (1 + np.exp(-(u - m) / w))

    curves = {"I": (3.4 * x / (x + 0.012), None), "II": (bet(x, 1.15, 120), None), "III": (bet(x, 0.75, 1.0), None),
              "IV": (bet(x * 0.6, 1.0, 120) + 1.35 * s(x, 0.72, 0.025), bet(x * 0.6, 1.0, 120) + 1.35 * s(x, 0.58, 0.025)),
              "V": (0.5 * x + 2.6 * s(x, 0.68, 0.03), 0.5 * x + 2.6 * s(x, 0.54, 0.03)),
              "VI": (1.05 * (s(x, 0.02, 0.004) + s(x, 0.42, 0.015) + s(x, 0.75, 0.015)), None)}
    for k, (name, (up, down)) in enumerate(curves.items()):
        x0, y0 = 0.55 + 4.5 * (k % 3), 5.35 - 4.45 * (k // 3)
        f = Plot(c, (x0, y0, x0 + 3.6, y0 + 3.1), (0, 1), (0, 4))
        f.axes()
        if down is not None:
            f.points(x, down, color=PULL, width=1.5, dash="dashed")
        keep = up <= 4
        f.points(x[keep], up[keep], color=SEAT, width=1.8)
        words(c, x0 + 0.12, y0 + 3.4, "Type " + name, pos="right")
        a, b = {"I": (2.3, 1.2), "II": (1.1, 2.5), "III": (0.9, 2.2), "IV": (0.65, 2.45), "V": (0.8, 2.2), "VI": (1.0, 2.55)}[name]
        block(c, x0 + a - 0.5, y0 + b - 0.35, x0 + a + 0.5, y0 + b + 0.35, fill=tint("#F59E0B", 0.55) if name in ("III", "V") else SOLID)
        if name == "I":
            for i in range(5):
                for j in range(3):
                    spot(c, x0 + a - 0.36 + 0.18 * i, y0 + b - 0.2 + 0.2 * j, 0.05, width=0.6)
        if name in ("IV", "V"):
            for i in range(3):
                for j in range(2):
                    spot(c, x0 + a - 0.3 + 0.3 * i, y0 + b - 0.16 + 0.32 * j, 0.11, width=0.8)
    words(c, 6.8, 0.35, "from left to right the relative pressure $x$, upwards the uptake $n$", color=GREY)


@figure("p8-07-real-three", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Uptake of nitrogen on three solids up to 16 millimoles per gram. The zeolite is at 7 at once and climbs slowly to a steep end. MCM-41 has a step near 0.4. The silica of solid balls has a knee and "
            "a slope and shoots up at the end.")
def real(c):
    """P8, Chapter 7, fig:por-real-three."""
    page(c, FULL, 3.0)
    f = Plot(c, (1.0, 1.1, 13.1, 6.8), (0, 1), (0, 16))
    f.axes(xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 4, 8, 12, 16), xlabel="relative pressure $x$", ylabel="uptake $n$, mmol/g")
    for solid, ink, hollow in (("nay", PRICE, False), ("mcm41", SEAT, True), ("silica", INK, False)):
        x, n = nitrogen(solid)
        f.points(x, n, color=ink, width=1.0, dash="solid" if solid != "silica" else "dashed")
        f.dots(x, n, r=1.7, color=ink, hollow=hollow)
    f.text(0.11, 8.9, "zeolite NaY", color=PRICE)
    f.text(0.62, 8.35, "MCM-41, even holes", color=SEAT)
    f.text(0.62, 2.9, "silica of solid balls")


@figure("p8-07-check-name-the-solid", size=(FULL * 0.9, 2.4), aspect="auto", kind="graph",
        alt="Two curves without names. P climbs slowly and has a step up near 0.85 and a step down near 0.74. Q is a cliff at the left end and then a flat line at 7.")
def name_it(c):
    """P8, Chapter 7, fig:por-check-solids."""
    page(c, FULL * 0.9, 2.4)
    f = Plot(c, (1.0, 1.1, 11.8, 5.3), (0, 1), (0, 15))
    f.axes(xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 5, 10, 15), xlabel="relative pressure $x$", ylabel="uptake $n$, mmol/g")
    x = np.linspace(0.0005, 0.99, 900)
    f.points(x, 7 * x / (x + 0.003), color=PRICE, width=1.8)
    fold(f, (0.0005, 0.99), [(8, 0.45, pressure(8, 2))], [(8, 0.45, pressure(8))], width_=1.8)
    f.text(0.93, 11.7, "P")
    f.text(0.2, 7.9, "Q", color=PRICE)


@figure("p8-07-pressure-to-width", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The width of the hole at rest against the relative pressure, with equal steps for equal factors. The line goes from 2 nanometres at 0.15 through 4.1 at 0.5 and 21 at 0.9 and gets steep at the end.")
def widths(c):
    """P8, Chapter 7, fig:por-pressure-to-width."""
    page(c, FULL, 2.9)
    f = Plot(c, (1.4, 1.1, 13.1, 6.5), (0, 1), (0, 2.3))
    f.axes(xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=[math.log10(v) for v in (1, 2, 5, 10, 20, 50, 100, 200)], fy=lambda v: f"{10**v:.0f}", xlabel="relative pressure $x$",
           ylabel="width $d$ of the hole, nm")
    f.curve(lambda u: np.log10(width(u)), 0.08, 0.32, color=PULL, width=1.8, dash="dashed")
    f.curve(lambda u: np.log10(width(u)), 0.32, 0.9893, color=PULL, width=2.0)
    for x, d in ((0.42, 3.5), (0.5, 4.1), (0.7, 7.1), (0.9, 21), (0.95, 40)):
        assert abs(width(x) / d - 1) < 0.02
        c.point(f.at(x, math.log10(width(x))), color=INK, r=2.6)
        f.text(x + (0.015 if d == 40 else -0.012), math.log10(width(x)) + (-0.1 if d == 40 else 0.13), f"{d:g} nm", pos="right" if d == 40 else "left")
    c.segment(f.at(0, math.log10(50)), f.at(0.96, math.log10(50)), color=GREY, width=0.8, dash="dashed")
    f.text(0.02, 1.82, "above 50 nm all pressures crowd together", pos="right", color=GREY)
    f.text(0.17, 0.13, "two or three molecules: too few for a liquid", pos="right", color=GREY)


@figure("p8-07-mcm41-step", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The points of MCM-41 between 0.2 and 0.6 on the way up and down. The step goes from about 5 to 9 millimoles per gram between 0.35 and 0.45. The scale above gives widths of 2.5 to 4.5 nanometres.")
def step(c):
    """P8, Chapter 7, fig:por-mcm-step."""
    page(c, FULL, 2.9)
    f = Plot(c, (1.0, 1.1, 9.6, 5.6), (0.2, 0.6), (0, 11))
    f.room(0.35, 0.45, SEAT, 0.86)
    f.axes(xticks=(0.2, 0.3, 0.4, 0.5, 0.6), yticks=(0, 3, 6, 9), xlabel="relative pressure $x$")
    words(c, 0.2, 6.6, "$n$, mmol/g", pos="right")
    c.segment((1.0, 5.6), (9.6, 5.6), color=INK, width=0.8)
    for d in (2.5, 3.0, 3.5, 4.0, 4.5):
        u = f.at(pressure(d), 0)[0]
        c.segment((u, 5.6), (u, 5.72), color=INK, width=0.8)
        words(c, u, 5.95, f"{d:.1f}")
    words(c, 6.6, 6.6, "width $d$ of the hole, nm")
    for branch, hollow, ink in (("ads", False, INK), ("des", True, PULL)):
        x, n = nitrogen("mcm41", branch)
        k = np.argsort(x)
        keep = (x[k] >= 0.2) & (x[k] <= 0.6)
        f.points(x[k][keep], n[k][keep], color=ink, width=0.9, dash="dashed" if hollow else "solid")
        f.dots(x[k][keep], n[k][keep], r=2.0, color=ink, hollow=hollow)
    lines(c, 10.1, 4.9, ["full dots: up", "rings: down", "", "after the step", "9.0 mmol/g, or", "0.31 mL of liquid"])


@figure("p8-07-loop", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two graphs. Left a computed solid with holes of 10, 11 and 12 nanometres: the way down lies far above the way up between 0.79 and 0.90. Right the points of MCM-41, whose two ways nearly fall together near 0.4.")
def loop(c):
    """P8, Chapter 7, fig:por-loop."""
    page(c, FULL, 2.8)
    f = Plot(c, (1.0, 1.1, 6.4, 5.7), (0.6, 1.0), (0, 18))
    f.axes(xticks=(0.6, 0.7, 0.8, 0.9, 1), yticks=(0, 5, 10, 15), xlabel="relative pressure $x$", ylabel="$n$, mmol/g, computed")
    fold(f, (0.6, 0.985), [(d, 0.2, pressure(d, 2)) for d in (10, 11, 12)], [(d, 0.2, pressure(d)) for d in (10, 11, 12)], width_=1.8)
    f.text(0.93, 5.2, "up")
    f.text(0.735, 13.0, "down", color=PULL)
    way(c, f.at(0.905, 5.7), f.at(0.905, 9.5))
    way(c, f.at(0.785, 13.0), f.at(0.785, 9.0), color=PULL)
    g = Plot(c, (7.9, 1.1, 13.2, 5.7), (0.2, 0.6), (0, 11))
    g.axes(xticks=(0.2, 0.3, 0.4, 0.5, 0.6), yticks=(0, 3, 6, 9), xlabel="relative pressure $x$", ylabel="$n$, mmol/g, MCM-41")
    for branch, hollow, ink in (("ads", False, INK), ("des", True, PULL)):
        x, n = nitrogen("mcm41", branch)
        k = np.argsort(x)
        keep = (x[k] >= 0.2) & (x[k] <= 0.6)
        g.points(x[k][keep], n[k][keep], color=ink, width=0.9, dash="dashed" if hollow else "solid")
        g.dots(x[k][keep], n[k][keep], r=1.8, color=ink, hollow=hollow)


@figure("p8-07-false-step-at-042", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three computed solids. On the way up they step at 0.85, 0.90 and 0.95. On the way down all three stay full and drop together near 0.45.")
def false_step(c):
    """P8, Chapter 7, fig:por-false-step."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.0, 1.1, 10.0, 5.7), (0.2, 1.0), (0, 20))
    f.axes(xticks=(0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 5, 10, 15, 20), xlabel="relative pressure $x$", ylabel="uptake $n$, mmol/g")
    f.room(0.42, 0.50, PRICE, 0.84)
    for d, v, ink, dash in ((8, 0.30, SEAT, "solid"), (12, 0.42, PRICE, "solid"), (20, 0.54, OTHER, "solid")):
        x = np.linspace(0.2, 0.985, 900)
        f.points(x, hole(x, d, v, pressure(d, 2)), color=ink, width=1.6, dash=dash)
        f.points(x, hole(x, d, v, 0.45), color=ink, width=1.2, dash="dashed")
        f.text(0.62, v / LIQUID + 0.95, f"caves of {d} nm", color=ink)
    lines(c, 10.4, 4.8, ["full line: up", "dashed: down", "", "Turned into a", "width, 0.45 gives", "3.7 nm, for each", "of the three."])
    assert abs(width(0.45) - 3.7) < 0.05


@figure("p8-07-from-step-to-list", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Above a curve that falls in one step near 0.74, from the right to the left. Below the list, volume for each nanometre against width, with one peak near 8 nanometres.")
def to_list(c):
    """P8, Chapter 7, fig:por-step-to-list."""
    page(c, FULL, 3.6)
    ds = np.linspace(5, 11.5, 131)
    v = np.exp(-(((ds - 8) / 0.7) ** 2) / 2)
    v *= 0.5 / v.sum()
    fulls = [pressure(d) for d in ds]
    f = Plot(c, (1.4, 5.5, 9.6, 8.5), (0.4, 1.0), (0, 16))
    f.axes(xticks=(0.4, 0.6, 0.8, 1), yticks=(0, 5, 10, 15), xlabel="relative pressure $x$, down from the right", ylabel="$n$, mmol/g")
    x = np.linspace(0.4, 0.985, 500)
    n = sum(hole(x, d, q, p) for d, q, p in zip(ds, v, fulls, strict=True))
    f.points(x, n, color=PULL, width=1.9)
    g = Plot(c, (1.4, 1.1, 9.6, 3.7), (4, 12), (0, 0.32))
    g.axes(xticks=(4, 6, 8, 10, 12), yticks=(0, 0.1, 0.2, 0.3), xlabel="width $d$, nm", ylabel="$\\Delta v/\\Delta d$, mL/(g nm)")
    for a in np.arange(5.5, 10.5, 0.5):
        q = v[(ds >= a - 1e-9) & (ds < a + 0.5 - 1e-9)].sum() / 0.5
        inside = 7.5 <= a < 8.5
        block(c, *g.at(a, 0), *g.at(a + 0.5, q), fill=tint(SEAT if inside else SOLID, 0.35), edge=INK, width=0.7)
    p, q = pressure(7.5), pressure(8.5)
    f.room(p, q, SEAT, 0.75)
    lines(c, 10.0, 7.9, ["The green piece:", "between $x$ = 0.72 and", "0.75 holes of 7.5 to", "8.5 nm lose their", "liquid."])
    lines(c, 10.0, 3.2, ["The same holes as", "two bars. The area", "of all the bars is", "0.50 mL/g."])
    way(c, (9.8, 5.7), (9.8, 4.0), color=SEAT, width=2.0)
    assert abs(p - 0.717) < 0.006 and abs(q - 0.752) < 0.006, (p, q)


def census(branch, face):
    """Bars (left, right, height) for the points of MCM-41, from the right end of the curve to the left, with the coat that gets thinner in the holes that are open already."""
    x, n = nitrogen("mcm41", branch)
    k = np.argsort(-x)
    x, n = x[k], n[k]
    open_, out = [], []
    for i in range(len(x) - 1):
        d1, d2, t1, t2 = width(x[i], face), width(x[i + 1], face), coat(x[i]), coat(x[i + 1])
        r, t = (d1 + d2) / 4, (t1 + t2) / 2
        left = (n[i] - n[i + 1]) * LIQUID - sum(2 * v / q**2 * (q - t) * (t1 - t2) for v, q in open_)
        v = max(left, 0) * (r / (r - t)) ** 2
        if v > 0:
            open_.append((v, r))
        if 0.3 < x[i + 1] < 0.47:
            out.append((d2, d1, v / (d1 - d2)))
    return out


@figure("p8-07-which-model", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two lists for one solid. With the face of a tube the peak stands at 2.3 nanometres, with the face of a ball at 3.3 nanometres. A mark at 3.5 nanometres shows the width from volume and wall.")
def models(c):
    """P8, Chapter 7, fig:por-which-model."""
    page(c, FULL, 2.8)
    left, right = census("ads", 2), census("des", 1)
    sums = [sum((b - a) * h for a, b, h in q) for q in (left, right)]
    top = max(h for _, _, h in left) * 1.12
    f = Plot(c, (1.3, 1.1, 9.4, 5.9), (1.8, 4.2), (0, top))
    f.axes(xticks=(2, 2.5, 3, 3.5, 4), yticks=(0, 0.5, 1, 1.5, 2), xlabel="width $d$, nm", ylabel="$\\Delta v/\\Delta d$, mL/(g nm)")
    for q, ink in ((left, PRICE), (right, SEAT)):
        for a, b, h in q:
            block(c, *f.at(a, 0), *f.at(b, max(h, 0)), fill=tint(ink, 0.55), edge=ink, width=0.9)
    f.upright(3.47, color=INK, width=1.6)
    f.show("room over wall", (3.62, top * 0.86), 3.47, top * 0.78, pos="right")
    lines(c, 9.8, 5.2, ["Orange: tube face,", f"way up, {sums[0]:.2f} mL/g", "", "Green: ball face,", f"way down, {sums[1]:.2f} mL/g", "", "In the solid: 0.31"])
    assert abs(sums[1] - 0.31) < 0.03 and abs(sums[0] - 0.51) < 0.05, sums


@figure("p8-07-room-in-a-gram", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Four bars of liquid nitrogen in one gram. The zeolite has 0.25 millilitres already at one hundredth, the carbon 0.33, MCM-41 0.09 and the silica 0.03. At 0.9 they hold 0.41, 0.59, 0.36 and 0.34.")
def room(c):
    """P8, Chapter 7, fig:por-room."""
    page(c, FULL, 2.6)
    f = Plot(c, (3.2, 1.1, 12.9, 6.2), (0, 0.65), (0, 4))
    f.axes(xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6), xlabel="liquid nitrogen, mL/g")
    for k, (solid, name) in enumerate((("nay", "zeolite NaY"), ("carbon", "carbon"), ("mcm41", "MCM-41"), ("silica", "silica, solid balls"))):
        x, n = nitrogen(solid)
        q = [float(np.interp(u, x, n)) * LIQUID for u in (0.01, 0.5, 0.9)]
        y = 3 - k
        for a, b, ink in ((0, q[0], tint(SEAT, 0.1)), (q[0], q[1], tint(SEAT, 0.5)), (q[1], q[2], tint(SEAT, 0.82))):
            block(c, *f.at(a, y + 0.2), *f.at(b, y + 0.8), fill=ink, edge=INK, width=0.8)
        words(c, 3.0, f.at(0, y + 0.5)[1], name, pos="left")
        f.text(q[2] + 0.01, y + 0.5, f"{q[2]:.2f}", pos="right")
    y = f.at(0, 0.5)[1]
    lines(c, 10.2, y + 1.2, ["dark: until $x$ = 0.01", "middle: until 0.5", "pale: until 0.9"], step=0.5)


def mercury_axes(c, f, y1, both=True):
    """A pressure axis with factors of ten, and above it the width of the door."""
    names = {-2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1000"}
    f.axes(xticks=range(-2, 4), fx=lambda v: names[int(v)], yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xlabel="pressure $p$, MPa")
    if both:
        c.segment((f.frame[0], y1), (f.frame[2], y1), color=INK, width=0.8)
        for d, name in ((100, "100 µm"), (10, "10 µm"), (1, "1 µm"), (0.1, "100 nm"), (0.01, "10 nm")):
            u = f.at(math.log10(DOOR / d), 0)[0]
            c.segment((u, y1), (u, y1 + 0.12), color=INK, width=0.8)
            words(c, u, y1 + 0.36, name)


@figure("p8-07-porogram", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Volume of mercury in a gram against the pressure from 0.01 to 1000 megapascals. The first step at 0.15 megapascals reaches 0.6 millilitres, then the curve is flat, and a second step at 106 reaches 1.12. "
            "The axis above gives doors of 10 micrometres and 14 nanometres.")
def porogram(c):
    """P8, Chapter 7, fig:por-porogram."""
    page(c, FULL, 3.2)
    f = Plot(c, (1.0, 1.1, 13.0, 6.5), (-2, 3), (0, 1.25))
    mercury_axes(c, f, 6.5)
    words(c, 0.2, 7.55, "mL/g", pos="right")
    words(c, 7.0, 7.45, "width of the door")
    p, v = mercury("intrusion")
    f.points(np.log10(p), v, color=INK, width=1.0)
    f.dots(np.log10(p), v, r=1.8, color=INK)
    f.show("doors of about 10 µm", (-0.45, 0.2), math.log10(0.146), 0.26, pos="right")
    f.show("doors of about 14 nm", (1.55, 0.93), math.log10(107), 0.9, pos="left")
    f.text(0.65, 0.73, "hardly any doors between them", color=GREY)


@figure("p8-07-mercury-stays", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The volume of mercury on the way in and on the way out. The way out stays at 1.12 until 40 megapascals, falls to 0.75 and then slowly to 0.55 at the last point, 0.115 megapascals.")
def stays(c):
    """P8, Chapter 7, fig:por-mercury-stays."""
    page(c, FULL, 2.9)
    f = Plot(c, (1.0, 1.1, 13.0, 6.4), (-2, 3), (0, 1.25))
    mercury_axes(c, f, 6.4, both=False)
    words(c, 0.2, 6.9, "volume of mercury, mL/g", pos="right")
    for branch, hollow, ink in (("intrusion", False, INK), ("extrusion", True, PULL)):
        p, v = mercury(branch)
        f.points(np.log10(p), v, color=ink, width=1.0, dash="dashed" if hollow else "solid")
        f.dots(np.log10(p), v, r=1.8, color=ink, hollow=hollow)
    f.text(2.25, 0.86, "in", pos="right")
    f.text(1.28, 0.95, "out", color=PULL, pos="left")
    x = math.log10(0.1146)
    c.segment(f.at(x, 0.57), f.at(x, 0.88), color=PULL, width=0.7)
    f.text(-1.85, 0.95, "The file ends here. 0.55 mL/g are left.", pos="right")


@figure("p8-07-lab-towel-expected", size=(FULL * 0.95, 2.5), aspect="auto", kind="graph",
        alt="The volume of the holes in a gram of paper falls from 9 millilitres at a density of 0.1 to 0.3 at a density of 1. Marks show kitchen paper at 6.8, a coffee filter at 2.1 and writing paper at 0.6.")
def paper(c):
    """P8, Chapter 7, fig:por-lab-expected."""
    page(c, FULL * 0.95, 2.5)
    f = Plot(c, (1.0, 1.1, 12.4, 5.5), (0, 1), (0, 10))
    f.axes(xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 2, 4, 6, 8, 10), xlabel="density of the sheet, g/cm³", ylabel="holes, mL/g")
    f.curve(lambda u: 1 / u - 1 / 1.5, 0.094, 1, color=SEAT, width=2.0)
    for name, g, h in (("kitchen paper", 40, 0.30), ("coffee filter", 55, 0.15), ("writing paper", 80, 0.10)):
        rho = g / h / 1000
        c.point(f.at(rho, 1 / rho - 1 / 1.5), color=INK, r=3)
        f.text(rho + 0.015, 1 / rho - 1 / 1.5 + 0.75, f"{name}, {1 / rho - 1 / 1.5:.1f}", pos="right")


@figure("p8-07-problem-powder", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three curves. A has a knee, a slope and a step up near 0.79 and down at 0.65. B has a knee and a slope and shoots up at the end. C is a cliff and a flat line at 7 millimoles per gram.")
def powder(c):
    """P8, Chapter 7, fig:por-problem-powder."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.0, 1.1, 12.9, 6.0), (0, 1), (0, 14))
    f.axes(xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 4, 8, 12), xlabel="relative pressure $x$", ylabel="uptake $n$, mmol/g")
    x = np.linspace(0.0005, 0.985, 900)
    d = width(0.65)
    fold(f, (0.0005, 0.985), [(d, 0.38, pressure(d, 2))], [(d, 0.38, 0.65)], width_=1.8)
    f.points(x[x < 0.96], bet(x[x < 0.96], 0.62, 100), color=OTHER, width=1.7)
    f.points(x, 7 * x / (x + 0.002), color=PRICE, width=1.8)
    f.text(0.88, 11.7, "A")
    f.text(0.88, 3.4, "B", color=OTHER)
    f.text(0.2, 7.8, "C", color=PRICE)


@figure("p8-07-problem-two-loops", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two loops side by side. Both fill at 0.90. R empties at 0.81 and S at 0.62.")
def two_loops(c):
    """P8, Chapter 7, fig:por-problem-loops."""
    page(c, FULL, 2.7)
    for x0, name, down in ((1.0, "R", 0.81), (7.7, "S", 0.62)):
        f = Plot(c, (x0, 1.1, x0 + 5.4, 5.7), (0.4, 1.0), (0, 18))
        f.axes(xticks=(0.4, 0.6, 0.8, 1), yticks=(0, 5, 10, 15), xlabel="relative pressure $x$", ylabel="uptake $n$, mmol/g")
        fold(f, (0.4, 0.985), [(11.6, 0.55, 0.90)], [(11.6, 0.55, down)], width_=1.8)
        f.text(0.46, 15.5, name)
        c.segment(f.at(down, 0), f.at(down, 4), color=PULL, width=0.8, dash="dotted")
        c.segment(f.at(0.9, 0), f.at(0.9, 6), color=INK, width=0.8, dash="dotted")
        f.text(down - 0.01, 1.2, f"{down}", pos="left", color=PULL)
        f.text(0.91, 1.2, "0.90", pos="right")


@figure("p8-07-problem-filter-plate", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Volume of mercury against the pressure. A first step at 0.03 megapascals reaches 0.30 millilitres per gram, a second one at 15 megapascals reaches 0.40.")
def plate(c):
    """P8, Chapter 7, fig:por-problem-plate."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.0, 1.1, 12.9, 6.0), (-2, 3), (0, 0.45))
    f.axes(xticks=range(-2, 4), fx=lambda v: ("0.01", "0.1", "1", "10", "100", "1000")[int(v) + 2], yticks=(0, 0.1, 0.2, 0.3, 0.4), xlabel="pressure $p$, MPa", ylabel="volume of mercury, mL/g")
    a, b = math.log10(0.030), math.log10(15)
    f.curve(lambda u: 0.30 / (1 + np.exp(-(u - a) / 0.05)) + 0.10 / (1 + np.exp(-(u - b) / 0.05)), color=INK, width=2.0)
    for x, name in ((a, "0.030"), (b, "15")):
        f.upright(x, y1=0.15 if x < 0 else 0.35, color=GREY, width=0.9)
        f.text(x + 0.06, 0.03, name, pos="right")


@figure("p8-07-problem-coat", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The relative pressure at which a coat in a tube of 10 nanometres is at rest, against its thickness. The line climbs to 0.83 at 1.9 nanometres and then falls. A dashed line for an open wall goes on climbing.")
def coat_in_tube(c):
    """P8, Chapter 7, fig:por-problem-coat."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.0, 1.1, 9.4, 6.0), (0.4, 4.2), (0, 1))
    f.axes(xticks=(1, 2, 3, 4), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xlabel="thickness $t$ of the coat, nm", ylabel="$x$ at rest")

    def rest(t):
        return np.exp(-5 * (0.354 / t) ** 3 - 0.953 / 2 / (5 - t))

    t = np.linspace(0.4, 4.2, 2000)
    k = int(np.argmax(rest(t)))
    assert abs(t[k] - 1.91) < 0.01 and abs(rest(t[k]) - 0.830) < 0.001
    f.points(t, np.exp(-5 * (0.354 / t) ** 3), color=GREY, width=1.4, dash="dashed")
    f.points(t[: k + 1], rest(t[: k + 1]), color=SEAT, width=2.0)
    f.points(t[k:], rest(t[k:]), color=PRICE, width=2.0)
    c.point(f.at(t[k], rest(t[k])), color=INK, r=3)
    lines(c, 9.8, 5.2, ["dashed: open wall", "", "green: at rest", "", "brown: no rest,", "the coat runs on"])


