"""P8, Chapter 6: the graphs from the open isotherms and from the results of the 61 laboratories."""

from _p8_gas import areas, bet, betsi, between, line, nitrogen, window
from _p8_seats import (
    BACK,
    FULL,
    GREY,
    INK,
    OTHER,
    PRICE,
    PULL,
    PUSH,
    SEAT,
    Plot,
    figure,
    lines,
    np,
    page,
    tint,
    words,
)

SILICA = nitrogen("silica")


def straight(x, n):
    return x / (n * (1 - x))


@figure("p8-06-silica-points", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Uptake of nitrogen on silica against the relative pressure from 0 to 1. The points climb steeply, bend near 0.1, go on nearly straight to 0.7 and shoot up at the end. On the "
            "way back the points lie a little below the first ones.")
def silica(c):
    """P8, Chapter 6, fig:bet-silica-points."""
    page(c, FULL, 2.9)
    f = Plot(c, (1.0, 1.1, 13.1, 6.5), (0, 1), (0, 16))
    f.axes(xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 4, 8, 12, 16), xlabel="relative pressure $x = p/p_0$", ylabel="uptake $n$, mmol/g")
    a, b = nitrogen("silica", "des")
    k = np.argsort(a)
    f.points(a[k], b[k], color=PULL, width=0.8, dash="dashed")
    f.dots(a, b, r=1.9, color=PULL, hollow=True)
    x, n = SILICA
    f.points(x, n, color=INK, width=0.8)
    f.dots(x, n, r=1.9, color=INK)
    f.show("steep: bare walls", (0.10, 5.2), 0.02, 1.15, pos="above")
    f.show("the bend", (0.24, 0.55), 0.11, 1.7, pos="right")
    f.show("a long slope", (0.45, 6.6), 0.45, 3.65, pos="above")
    f.show("nearly a liquid", (0.80, 14.0), 0.94, 15.0, pos="left")
    f.show("gas comes out", (0.62, 8.6), 0.747, 5.75, pos="above", color=PULL)


@figure("p8-06-knee-close", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The first part of the silica curve up to a relative pressure of 0.4. Three places on the round bend are marked, at 1.6, 1.9 and 2.3 millimoles per gram.")
def knee(c):
    """P8, Chapter 6, fig:bet-knee-close."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.0, 1.1, 9.8, 5.7), (0, 0.4), (0, 3.6))
    f.axes(xticks=(0, 0.1, 0.2, 0.3, 0.4), yticks=(0, 1, 2, 3), xlabel="relative pressure $x$", ylabel="uptake $n$, mmol/g")
    x, n = between(*SILICA, 0, 0.39)
    f.points(x, n, color=INK, width=0.9)
    f.dots(x, n, r=1.7, color=INK)
    for name, u, ink in (("A", 0.0855, PRICE), ("B", 0.1275, SEAT), ("C", 0.1935, PULL)):
        v = float(np.interp(u, x, n))
        c.segment(f.at(u, v), f.at(u, 0), color=ink, width=1.0, dash="dashed")
        c.segment(f.at(u, v), f.at(0, v), color=ink, width=1.0, dash="dashed")
        c.circle(f.at(u, v), 0.17, color=ink, fill=None, width=1.6)
        f.text(u + 0.006, 0.28, name, color=ink, pos="right")
    lines(c, 10.3, 4.6, ["Which is the knee?", "A: 1.6 mmol/g", "B: 1.9 mmol/g", "C: 2.3 mmol/g"])


@figure("p8-06-check-no-knee", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two curves with the same number of seats. Curve 1 jumps up at once and has a sharp bend. Curve 2 begins flat and climbs without any bend to the right.")
def no_knee(c):
    """P8, Chapter 6, fig:bet-check-no-knee."""
    page(c, FULL, 2.3)
    f = Plot(c, (1.0, 1.0, 9.8, 5.0), (0, 0.8), (0, 4))
    f.axes(xticks=(0, 0.2, 0.4, 0.6, 0.8), yticks=(0, 1, 2, 3, 4), xlabel="relative pressure $x$", ylabel="uptake in full layers")
    f.curve(lambda u: bet(u, 1, 300), 0, 0.75, color=INK, width=1.6)
    f.curve(lambda u: bet(u, 1, 1.5), 0, 0.74, color=PULL, width=1.6, dash="dashed")
    f.text(0.12, 1.55, "1")
    f.text(0.36, 0.42, "2", color=PULL)
    lines(c, 10.3, 3.6, ["the same number", "of seats on both"], color=GREY)


@figure("p8-06-straight-form", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="x divided by n times one minus x, against x, for silica. Nine points between 0.05 and 0.30 lie on a straight line that meets the upright axis at 0.022. Points after 0.35 lie above "
            "the line.")
def form(c):
    """P8, Chapter 6, fig:bet-straight-form."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.4, 1.1, 9.8, 5.9), (0, 0.55), (0, 0.3))
    f.axes(xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), yticks=(0, 0.1, 0.2, 0.3), xlabel="relative pressure $x$", ylabel="$x/[n(1-x)]$, g/mmol")
    f.room(0.05, 0.30, SEAT, 0.88)
    x, n = SILICA
    w = window(x, n, 0.05, 0.30)
    f.curve(lambda u: w["cut"] + w["slope"] * u, color=PRICE, width=1.3)
    inside = (x >= 0.05) & (x <= 0.30)
    near = x < 0.55
    f.dots(x[inside], straight(x, n)[inside], r=2.1, color=INK)
    f.dots(x[near & ~inside], straight(x, n)[near & ~inside], r=2.1, color=INK, hollow=True)
    f.text(0.175, 0.265, "the window")
    f.show("cut 0.022", (0.105, 0.012), 0.002, w["cut"], pos="right")
    lines(c, 10.2, 4.6, ["slope: 0.429 g/mmol", "cut: 0.022 g/mmol", "$n_\\mathrm{m}$ = 2.22 mmol/g", "$C$ = 20.8"])


@figure("p8-06-choose-the-window", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The silica in its straight form with two lines. The line through the points from 0.05 to 0.30 gives 217 square metres. The line through the points from 0.01 to 0.10 is steeper "
            "and gives 164.")
def choose(c):
    """P8, Chapter 6, fig:bet-choose."""
    page(c, FULL, 2.9)
    f = Plot(c, (1.4, 1.1, 9.6, 6.4), (0, 0.4), (0, 0.24))
    f.axes(xticks=(0, 0.1, 0.2, 0.3, 0.4), yticks=(0, 0.05, 0.1, 0.15, 0.2), xlabel="relative pressure $x$", ylabel="$x/[n(1-x)]$, g/mmol")
    x, n = SILICA
    for a, b, ink, y, dash in ((0.05, 0.30, SEAT, 0.222, "solid"), (0.01, 0.10, PUSH, 0.202, "dashed")):
        w = window(x, n, a, b)
        f.curve(lambda u, w=w: w["cut"] + w["slope"] * u, 0, min(0.4, (0.24 - w["cut"]) / w["slope"]), color=ink, width=1.4, dash=dash)
        c.segment(f.at(a, y), f.at(b, y), color=ink, width=3.0)
    near = x < 0.4
    f.dots(x[near], straight(x, n)[near], r=2.0, color=INK)
    lines(c, 10.0, 6.1, ["\\textbf{0.05 to 0.30}", "$C$ = 20.8", "217 m²/g", "keeps all four rules"], color=SEAT)
    lines(c, 10.0, 3.6, ["\\textbf{0.01 to 0.10}", "$C$ = 63", "164 m²/g", "breaks rule 3"], color=PUSH)


@figure("p8-06-rouquerol-curve", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="n times one minus x against x for three solids, each divided by its top. The zeolite has its top at 0.035, the carbon at 0.093 and the silica at 0.34. After the top each curve falls.")
def rouquerol(c):
    """P8, Chapter 6, fig:bet-rouquerol."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.2, 1.1, 12.9, 5.9), (0, 0.6), (0.5, 1.05))
    f.axes(xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6), yticks=(0.5, 0.6, 0.7, 0.8, 0.9, 1), xlabel="relative pressure $x$", ylabel="$n(1-x)$, divided by its top")
    for solid, ink, dash, name, at in (("nay", OTHER, "dotted", "zeolite NaY", (0.22, 0.66)), ("carbon", INK, "dashed", "carbon", (0.22, 0.59)), ("silica", SEAT, "solid", "silica", (0.22, 0.73))):
        x, n = nitrogen(solid)
        k = (x < 0.6) & (x > 1e-4)
        y = n * (1 - x)
        y = y / y[k].max()
        keep = k & (y >= 0.5)
        f.points(x[keep], y[keep], color=ink, width=1.6, dash=dash)
        top = x[k][np.argmax(y[k])]
        f.dots([top], [1.0], r=3.0, color=ink)
        f.points((at[0], at[0] + 0.05), (at[1], at[1]), color=ink, width=1.6, dash=dash)
        f.text(at[0] + 0.06, at[1], name, color=ink, pos="right")
        f.text(top + (0.022 if solid != "silica" else 0), 1.035, f"{top:.3f}" if top < 0.05 else f"{top:.2f}", color=ink)


@figure("p8-06-negative-c", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Left: the zeolite in the straight form, with points from 0.05 to 0.30 on a line. Right: the corner near zero, much larger. The line meets the upright axis at minus 0.0023, below zero.")
def negative(c):
    """P8, Chapter 6, fig:bet-negative-c."""
    page(c, FULL, 2.7)
    x, n = nitrogen("nay")
    w = window(x, n, 0.05, 0.30)
    k = (x >= 0.05) & (x <= 0.30)
    f = Plot(c, (1.4, 1.1, 6.6, 5.9), (0, 0.32), (0, 0.055))
    f.axes(xticks=(0, 0.1, 0.2, 0.3), yticks=(0, 0.02, 0.04), xlabel="relative pressure $x$", ylabel="$x/[n(1-x)]$, g/mmol")
    f.points([0.0142, 0.31], [w["cut"] + w["slope"] * u for u in (0.0142, 0.31)], color=PRICE, width=1.3)
    f.dots(x[k], straight(x, n)[k], r=1.9, color=INK)
    f.text(0.11, 0.046, "$R^2 = 0.997$")
    g = Plot(c, (9.0, 1.1, 13.1, 5.9), (0, 0.06), (-0.004, 0.008))
    g.axes(xticks=(0, 0.02, 0.04, 0.06), yticks=(-0.004, 0, 0.004, 0.008), xlabel="$x$", ylabel="the corner", zero=True)
    g.points([0, 0.06], [w["cut"], w["cut"] + 0.06 * w["slope"]], color=PRICE, width=1.3)
    k = (x > 0.05) & (x < 0.06)
    g.dots(x[k], straight(x, n)[k], r=1.9, color=INK)
    g.dots([0], [w["cut"]], r=2.8, color=PUSH)
    g.text(0.004, -0.0032, "cut $-$0.0023, so $C = -71$", color=PUSH, pos="right")


@figure("p8-06-windows-of-four-solids", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Four bars over a scale of the relative pressure with equal steps for equal factors. From their left ends the allowed windows end at 0.035 for the zeolite, 0.093 for the carbon, "
            "0.34 for the silica and 0.37 for MCM-41. The usual window from 0.05 to 0.30 is a stripe.")
def four(c):
    """P8, Chapter 6, fig:bet-four-windows."""
    page(c, FULL, 2.4)
    f = Plot(c, (3.0, 1.1, 13.0, 5.3), (-3, 0), (0, 4))
    f.axes(left=False)
    for v, s in ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1")):
        c.segment((f.at(v, 0)[0], 1.01), (f.at(v, 0)[0], 1.1), color=INK, width=0.6)
        words(c, f.at(v, 0)[0], 0.78, s, size="footnotesize")
    words(c, 8.0, 0.3, "relative pressure $x$")
    f.room(np.log10(0.05), np.log10(0.30), GREY, 0.8)
    words(c, f.at(np.log10(0.122), 0)[0], 5.65, "the usual window", color=GREY)
    for k, (solid, name, ink) in enumerate((("nay", "zeolite NaY", OTHER), ("carbon", "carbon", INK), ("silica", "silica", SEAT), ("mcm41", "MCM-41", PULL))):
        x, n = betsi("MCM-41") if solid == "mcm41" else nitrogen(solid)
        j = x < 0.6
        y = (n * (1 - x))[j]
        top = float(x[j][np.argmax(y)])
        v = 3.45 - k
        a, b = f.at(-3, v), f.at(np.log10(top), v)
        c.polygon([(a[0], a[1] - 0.22), (b[0], a[1] - 0.22), (b[0], a[1] + 0.22), (a[0], a[1] + 0.22)], fill=tint(ink, 0.45), color=None)
        c.segment((b[0], b[1] - 0.32), (b[0], b[1] + 0.32), color=ink, width=2.0)
        words(c, 2.8, a[1], name, pos="left", color=ink)
        words(c, b[0] + 0.12, b[1], f"{top:.3f}" if top < 0.05 else f"{top:.2f}", pos="right", color=INK)


@figure("p8-06-areas-of-61", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Eight solids with a point for the mean of the laboratories and a bar for the distance from the lowest to the highest result. The bars go from 356 square metres per gram for "
            "Zeolite-13X to 7584 for NU-1104.")
def spread(c):
    """P8, Chapter 6, fig:bet-areas-of-61."""
    page(c, FULL, 3.0)
    f = Plot(c, (3.2, 1.1, 11.2, 7.1), (0, 9600), (0, 8))
    f.axes(xticks=(0, 2000, 4000, 6000, 8000), xlabel="area, m²/g", left=False, fx=lambda v: f"{int(v):,}" if v >= 10000 else f"{int(v)}")
    pick = ("Zeolite-13X", "MCM-41", "HKUST-1", "ZIF-8", "MIL-101", "TPB-DMTP-COF", "NU-1102", "NU-1104")
    table = {r["solid"]: r for r in areas()}
    words(c, 11.6, 7.25, "bar, m²/g", pos="right", color=GREY)
    for k, name in enumerate(pick):
        r = table[name]
        m, d, v = float(r["mean_of_61_m2_per_g"]), float(r["range_of_61_m2_per_g"]), 7.5 - k
        a, b = f.at(max(m - d / 2, 0), v), f.at(m + d / 2, v)
        c.segment(a, b, color=PULL, width=4.0, layer=BACK)
        f.dots([m], [v], r=2.6, color=INK)
        words(c, 3.0, a[1], name, pos="left")
        words(c, 11.6, a[1], str(int(d)), pos="right")


@figure("p8-06-one-case-far-apart", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="One scale of area from 0 to 10,000 square metres per gram for NU-1104. The lowest result is 1757, the mean 5553, the program BETSI gives 5684, and the highest is 9341.")
def one(c):
    """P8, Chapter 6, fig:bet-one-case."""
    page(c, FULL, 2.2)
    f = Plot(c, (0.6, 1.2, 12.8, 3.4), (0, 10000), (0, 1))
    f.axes(xticks=(0, 2000, 4000, 6000, 8000, 10000), xlabel="area of NU-1104, m²/g", left=False, fx=lambda v: f"{int(v):,}" if v >= 10000 else f"{int(v)}")
    a, b = f.at(1757, 0.5), f.at(9341, 0.5)
    c.segment(a, b, color=PULL, width=5.0, layer=BACK)
    for v, s, dx in ((1757, ("the lowest", "1757"), 0), (9341, ("the highest", "9341"), 0), (5553, ("mean of 61", "5553"), -1.25), (5684, ("BETSI", "5684"), 1.0)):
        p = f.at(v, 0.5)
        c.point(p, color=INK, r=3.0)
        words(c, p[0] + dx, 4.75, s[0])
        words(c, p[0] + dx, 4.3, s[1])
        c.segment((p[0], p[1] + 0.15), (p[0] + dx, 3.95), color=GREY, width=0.7)
    words(c, (a[0] + b[0]) / 2, 1.75, "more than a factor of 5")


@figure("p8-06-water-in-food", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Water on a biscuit against the water activity. The model curve and a BET curve agree up to 0.4. Then the BET curve climbs far above the model.")
def water(c):
    """P8, Chapter 6, fig:bet-water-in-food."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.0, 1.1, 9.8, 5.7), (0, 1), (0, 30))
    f.axes(xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 10, 20, 30), xlabel="water activity $a_\\mathrm{w}$, which is $x$", ylabel="water, g per 100 g dry")

    def gab(a):
        return 7 * 15 * 0.75 * a / ((1 - 0.75 * a) * (1 - 0.75 * a + 15 * 0.75 * a))

    u = np.linspace(0.05, 0.35, 13)
    slope, cut, _ = line(u, u / (gab(u) * (1 - u)))
    layer, k = 1 / (slope + cut), 1 + slope / cut
    f.room(0.05, 0.35, SEAT, 0.88)
    f.curve(gab, 0, 0.98, color=INK, width=1.7)
    f.curve(lambda a: bet(a, layer, k), 0, 0.80, color=PUSH, width=1.4, dash="dashed")
    f.text(0.66, 27, "BET", color=PUSH, pos="left")
    f.text(0.86, 15.2, "the food", pos="right")
    lines(c, 10.2, 4.5, ["fitted part:", "0.05 to 0.35", f"BET layer: {layer:.1f} g", "layer in E3: 7 g"], color=INK)


@figure("p8-06-lab-ten-windows", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="An empty sheet for the data lab. Below is the relative pressure from 0 to 0.4, at the left the area from 140 to 240 square metres per gram. Ten rows wait for ten windows.")
def sheet(c):
    """P8, Chapter 6, fig:bet-lab-sheet."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.2, 1.1, 8.6, 5.7), (0, 0.55), (140, 240))
    f.axes(xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), yticks=(140, 160, 180, 200, 220, 240), xlabel="from where to where, $x$", ylabel="area of the silica, m²/g")
    for v in range(150, 241, 10):
        f.level(v, color="#E5E7EB", width=0.6, dash="solid")
    for v in np.arange(0.05, 0.56, 0.05):
        f.upright(v, color="#E5E7EB", width=0.6, dash="solid")
    f.points([0.05, 0.30], [217, 217], color=SEAT, width=3.0)
    f.text(0.175, 224, "the first one is done", color=SEAT)
    lines(c, 9.0, 4.8, ["Draw one bar", "for each window.", "Full: all rules kept.", "Broken: a rule broken."])


@figure("p8-06-lab-mcm41", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Uptake of nitrogen on MCM-41 against the relative pressure up to 0.6. The points bend early, climb slowly to 13.5 at 0.28, and jump to 20 between 0.30 and 0.37.")
def jump(c):
    """P8, Chapter 6, fig:bet-lab-jump."""
    page(c, FULL, 2.6)
    x, n = betsi("MCM-41")
    f = Plot(c, (1.0, 1.1, 9.8, 5.7), (0, 0.6), (0, 25))
    f.axes(xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6), yticks=(0, 5, 10, 15, 20, 25), xlabel="relative pressure $x$", ylabel="uptake $n$, mmol/g")
    f.room(0.30, 0.375, PUSH, 0.85)
    k = x < 0.6
    f.points(x[k], n[k], color=INK, width=0.8)
    f.dots(x[k], n[k], r=1.9, color=INK)
    lines(c, 10.2, 4.0, ["In the stripe all pores", "fill at once. No layer", "is counted there."], color=PUSH)
