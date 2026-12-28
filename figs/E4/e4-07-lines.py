"""E4, Chapter 7: the drawing of strontium against rubidium. The fourteen samples come from data/E4/meteorites-rb-sr (Murthy and Compston
1964), all other points are invented and stand as open rings."""

from _e4_rbd import (
    BAD,
    BLACK,
    BROWN,
    FILL,
    FULL,
    GREY,
    INK,
    LEAF,
    MARK,
    MELT,
    PALE,
    W,
    Plot,
    bold,
    card,
    figure,
    lines,
    math,
    np,
    page,
    ring,
    signed,
    tint,
    way,
    words,
)
from _e4_wcl import ARGON, LEAD, STRONTIUM, best, ga, grown, spot, stones, table

XR, YR = "$^{87}$Rb$/^{86}$Sr", "$^{87}$Sr$/^{86}$Sr"
RED = BAD


@figure("e4-07-one-number-two-ages", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="A graph of strontium-87 against rubidium-87, both divided by strontium-86. One full dot stands at 0.709 and 0.7467. A line from the start 0.6997 climbs to it more steeply and gives 4.60 thousand million years. A line from the start 0.7050 is flatter and gives 4.10.")
def guesses(c):
    """E4, Chapter 7, fig:wcl-one-number."""
    page(c, FULL, 2.8)
    p = Plot(c, (1.3, 1.1, 9.0, 6.4), (0, 0.8), (0.695, 0.755))
    p.axes((0, 0.2, 0.4, 0.6, 0.8), (0.70, 0.71, 0.72, 0.73, 0.74, 0.75), XR, YR, fy="{:.2f}")
    x, y = 0.709, 0.7467
    for y0, color, want, h in ((0.6997, LEAD, 4.60, 4.55), (0.7050, MELT, 4.10, 2.7)):
        s = (y - y0) / x
        assert abs(ga(s) - want) < 0.005, ga(s)
        p.line((0, y0), (0.8, y0 + 0.8 * s), color=color, width=1.8)
        ring(c, p.at(0, y0), color)
        bold(c, 9.6, h + 0.5, f"start {y0:.4f}", pos="right", color=color)
        words(c, 9.6, h, f"slope {s:.4f}", pos="right")
        words(c, 9.6, h - 0.5, f"age {want:.2f} Ga", pos="right")
    spot(c, p.at(x, y), INK, 0.11)
    words(c, 6.3, 6.05, "one measured stone")
    words(c, 9.6, 1.2, "open: guessed", pos="right", color=GREY)


@figure("e4-07-check-which-guess", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Four cards with invented minerals. Plagioclase has x = 0.10 and y = 0.7064. The whole rock has x = 0.80 and y = 0.7162. Feldspar with potassium has x = 2.5 and y = 0.7401. A mica has x = 45 and y = 1.337. Below each card stand the two guesses for the start, 0.700 and 0.705.")
def which(c):
    """E4, Chapter 7, fig:wcl-check-which-guess."""
    page(c, FULL, 2.2)
    s = grown(1.0)
    for k, (name, x, y, color) in enumerate((("plagioclase", "0.10", "0.7064", GREY), ("whole rock", "0.80", "0.7162", BLACK), ("K-feldspar", "2.5", "0.7401", MELT), ("mica", "45", "1.337", ARGON))):
        assert abs(0.705 + s * float(x) - float(y)) < 6e-4, (name, 0.705 + s * float(x))
        x0 = 0.05 + 3.4 * k
        card(c, x0, 0.1, x0 + 3.16, 5.4, color=color)
        bold(c, x0 + 1.58, 4.95, name)
        words(c, x0 + 1.58, 4.1, f"$x$ = {x}")
        words(c, x0 + 1.58, 3.5, f"$y$ = {y}")
        c.segment((x0 + 0.3, 2.9), (x0 + 2.86, 2.9), color=PALE, width=1.0)
        words(c, x0 + 1.58, 2.35, "the start was")
        words(c, x0 + 1.58, 1.65, "0.700\\quad or")
        words(c, x0 + 1.58, 1.05, "0.705\\quad ?")


@figure("e4-07-each-point-climbs", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Squared paper with the mother to the right and the daughter upward. Two open rings lie on a level line, one near the upright axis and one ten times as far from it. The near one takes one step to the left and up, the far one takes ten such steps. The new places lie on a tilted straight line that meets the axis where the level line met it.")
def climbs(c):
    """E4, Chapter 7, fig:wcl-each-point."""
    page(c, FULL, 2.9)
    x0, y0, u = 1.2, 2.0, 0.36
    for k in range(32):
        c.segment((x0 + k * u, 1.3), (x0 + k * u, 6.1), color=PALE, width=0.4)
    for k in range(14):
        c.segment((x0, 1.3 + k * u + 0.0), (x0 + 31 * u, 1.3 + k * u), color=PALE, width=0.4)
    way(c, (x0, 1.3), (x0 + 11.7, 1.3), width=1.1)
    way(c, (x0, 1.3), (x0, 6.5), width=1.1)
    words(c, x0 + 11.6, 0.85, "mothers for each quiet neighbour, $x$", pos="left")
    words(c, x0 - 0.1, 6.85, "daughters for each quiet neighbour, $y$", pos="right")
    y0 = 1.3 + 2 * u
    c.segment((x0, y0), (x0 + 31 * u, y0), color=GREY, width=1.4, dash="dashed")
    slope = 1 / 1.9
    c.segment((x0, y0), (x0 + 21 * u, y0 + 21 * u * slope), color=STRONTIUM, width=1.6)
    for far, n in ((2.9, 1), (29, 10)):
        for k in range(n):
            a, b = x0 + (far - k) * u, y0 + k * u
            c.segment((a, b), (a - u, b), color=RED, width=1.3, layer=MARK)
            c.segment((a - u, b), (a - u, b + u), color=RED, width=1.3, layer=MARK)
        ring(c, (x0 + far * u, y0), GREY)
        ring(c, (x0 + (far - n) * u, y0 + n * u), STRONTIUM)
    words(c, 3.3, 1.66, "one step")
    words(c, 11.2, 4.6, "ten steps")
    words(c, 9.4, 0.3, "level: the start", color=GREY)
    words(c, 4.2, 0.3, "blue: later", color=STRONTIUM)


@figure("e4-07-the-line-turns", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Strontium against rubidium for four invented minerals. At the start they lie on a level line at 0.705. After 1.5, 3 and 4.5 thousand million years they lie on straight lines that climb more and more steeply. All lines meet the upright axis at 0.705, and the points move up and a little to the left.")
def turns(c):
    """E4, Chapter 7, fig:wcl-line-turns."""
    page(c, FULL, 3.1)
    p = Plot(c, (1.3, 1.1, 11.6, 7.2), (0, 3.2), (0.68, 0.92))
    p.axes((0, 1, 2, 3), (0.70, 0.75, 0.80, 0.85, 0.90), XR, YR, fy="{:.2f}")
    colors = {0: GREY, 1.5: "#60A5FA", 3.0: "#2563EB", 4.5: "#1E3A8A"}
    for t, color in colors.items():
        s = grown(t)
        p.line((0, 0.705), (3.12, 0.705 + 3.12 * s), color=color, width=1.6, dash="dashed" if t == 0 else "solid")
        for a in (0.2, 1, 2, 3):
            x = a / (1 + s)
            ring(c, p.at(x, 0.705 + a - x), color)
        u, v = p.at(3.12, 0.705 + 3.12 * s)
        words(c, u + 0.12, v, "the start" if t == 0 else f"{t:g} Ga", pos="right", color=color)
    for a in (1, 2, 3):
        p.points([a / (1 + grown(t)) for t in np.linspace(0, 4.5, 31)], [0.705 + a - a / (1 + grown(t)) for t in np.linspace(0, 4.5, 31)], color=GREY, width=0.8, dash="dotted")
    words(c, *p.at(0.12, 0.692), "0.705, and it stays", pos="right")
    words(c, W - 0.1, 0.35, "model", pos="left", color=GREY)


@figure("e4-07-slope-to-age", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A nearly straight curve gives the age in thousand million years for each slope from 0 to 0.08. The mark at the slope 0.0659 reads 4.57.")
def slope(c):
    """E4, Chapter 7, fig:wcl-slope-to-age."""
    page(c, FULL, 2.6)
    p = Plot(c, (1.2, 1.1, 12.6, 5.9), (0, 0.08), (0, 6))
    for k in range(1, 7):
        p.line((0, k), (0.08, k), color=PALE, width=0.4)
    for k in range(1, 9):
        p.line((k / 100, 0), (k / 100, 6), color=PALE, width=0.4)
    p.axes([k / 100 for k in range(9)], range(7), "slope $s$", "age in Ga", fx="{:.2f}")
    xs = np.linspace(0, 0.08, 81)
    p.points(xs, [ga(s) for s in xs], color=STRONTIUM, width=2.0)
    p.line((0.0659, 0), (0.0659, ga(0.0659)), color=RED, dash="dashed", width=1.2)
    p.line((0, ga(0.0659)), (0.0659, ga(0.0659)), color=RED, dash="dashed", width=1.2)
    spot(c, p.at(0.0659, ga(0.0659)), RED, 0.1)
    words(c, *p.at(0.0635, 5.1), "0.0659 gives 4.57", pos="left")


GROUPS = (("Peace", "Peace River", STRONTIUM, "o"), ("Orgueil", "Orgueil", MELT, "s"), ("Murray", "Murray", ARGON, "t"), ("Mokoia", "Mokoia", LEAD, "d"), ("Lance", "Lancé", BROWN, "v"))


def sign(c, u, v, shape, color, hollow=False, r=0.12):
    fill = "white" if hollow else color
    if shape == "o":
        c.circle((u, v), r, color=color, fill=fill, width=1.4, layer=MARK)
        return
    pts = {"s": [(-0.9, -0.9), (0.9, -0.9), (0.9, 0.9), (-0.9, 0.9)], "t": [(-1.1, -0.8), (1.1, -0.8), (0, 1.2)], "d": [(-1.25, 0), (0, -1.25), (1.25, 0), (0, 1.25)],
           "v": [(-1.1, 0.8), (1.1, 0.8), (0, -1.2)]}[shape]
    c.polygon([(u + r * a, v + r * b) for a, b in pts], color=color, fill=fill, width=1.4, layer=MARK)


def group(name):
    return next(g for g in GROUPS if name.startswith(g[0]))


def fourteen():
    st = stones()
    return st, best([q[1] for q in st], [q[2] for q in st])


@figure("e4-07-fourteen-samples", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Fourteen measured points of five meteorites, with rubidium to the right and strontium upward. Two points of Mokoia lie far to the left near 0.21, Lancé at 0.27, Murray at 0.47, and the rest between 0.48 and 0.79. The best line has the slope 0.0659 and meets the upright axis at 0.6997. Two signs are open.")
def samples(c):
    """E4, Chapter 7, fig:wcl-fourteen."""
    page(c, FULL, 3.4)
    st, (s, b, us, ub, sc, m) = fourteen()
    assert len(st) == 14 and f"{s:.4f} {b:.4f}" == "0.0659 0.6997", (s, b)
    p = Plot(c, (1.35, 1.1, 10.4, 7.9), (0, 0.9), (0.69, 0.76))
    p.axes((0, 0.2, 0.4, 0.6, 0.8), (0.69, 0.70, 0.71, 0.72, 0.73, 0.74, 0.75, 0.76), XR, YR, fy="{:.2f}")
    p.line((0, b), (0.88, b + 0.88 * s), color=INK, width=1.6)
    opens = 0
    for name, x, y, hollow in st:
        g = group(name)
        opens += hollow
        sign(c, *p.at(x, y), g[3], g[2], hollow)
    for k, (_, name, color, shape) in enumerate(GROUPS):
        sign(c, 10.95, 5.0 - 0.55 * k, shape, color)
        words(c, 11.25, 5.0 - 0.55 * k, name, pos="right")
    lines(c, 4.0, 7.35, ["slope 0.0659, so 4.57 Ga"], pos="center")
    words(c, *p.at(0.05, 0.6955), "start 0.6997", pos="right")
    assert opens == 2, opens


@figure("e4-07-misses-of-the-line", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Fourteen bars show how far each sample misses the best line, in thousandths. Three chondrules of Peace River lie 3.8, 4.9 and 4.5 below it and the fourth 4.2 above. The other ten miss it by at most 3.7. Six lie below the line and eight above.")
def misses(c):
    """E4, Chapter 7, fig:wcl-misses."""
    page(c, FULL, 3.6)
    st, (s, b, *_) = fourteen()
    p = Plot(c, (4.6, 0.9, 12.6, 8.75), (-6, 6), (0, 14))
    for k in (-6, -4, -2, 2, 4, 6):
        p.line((k, 0), (k, 14), color=PALE, width=0.4)
    for k in (-6, -4, -2, 0, 2, 4, 6):
        words(c, p.at(k, 0)[0], 0.62, signed(k))
    words(c, 8.6, 0.15, "miss in units of 0.001; the line stands at 0")
    p.line((0, 0), (0, 14), width=1.3)
    want = (-3.8, -4.9, -4.5, 4.2, 1.7, 0.3, 1.9, 3.7, 2.2, -0.4, -0.9, -1.0, 0.8, 0.7)
    low = 0
    for k, (name, x, y, _) in enumerate(st):
        d = 1000 * (y - b - s * x)
        assert abs(d - want[k]) < 0.06, (name, d)
        low += d < 0
        g = group(name)
        q = 13.5 - k
        a, e = sorted((p.at(0, q)[0], p.at(d, q)[0]))
        h = p.at(0, q)[1]
        c.polygon([(a, h - 0.17), (e, h - 0.17), (e, h + 0.17), (a, h + 0.17)], color=g[2], fill=tint(g[2], 0.35), width=0.9, layer=FILL)
        words(c, 4.45, h, name.replace("-", " ").replace("Lance", "Lancé"), pos="left")
    assert low == 6, low


def spread(n, seed):
    """n lines (slope, start) by chance from the doubt of slope and start and from the way in which both hang together."""
    _, (s, b, us, ub, sc, m) = fourteen()
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        ds = us * rng.standard_normal()
        mid = sc / math.sqrt(14) * rng.standard_normal()     # the height of the line at the mean of x, on its own
        out.append((s + ds, b + mid - m * ds))
    return out


SEED = 1964                                                  # the year of the report, and not chosen for a nice picture


@figure("e4-07-many-lines-fit", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Left: the fourteen points with twenty thin lines through them. The lines run close together in the middle of the points and part at both ends. Right: the age of each of the twenty lines as a ring on a scale from 3.6 to 5.4 thousand million years, and a bar for 4.57 with 0.28 to each side.")
def many(c):
    """E4, Chapter 7, fig:wcl-many-lines."""
    page(c, FULL, 3.2)
    st, _ = fourteen()
    p = Plot(c, (1.35, 1.1, 8.6, 7.4), (0, 0.9), (0.69, 0.76))
    p.axes((0, 0.2, 0.4, 0.6, 0.8), (0.69, 0.71, 0.73, 0.75), XR, YR, fy="{:.2f}")
    a = Plot(c, (10.9, 1.1, 12.6, 7.4), (0, 1), (3.6, 5.4))
    a.axes((), (3.6, 4.0, 4.4, 4.8, 5.2), "", "age in Ga", fy="{:.1f}")
    ages = []
    for k, (s, b) in enumerate(spread(20, SEED)):
        p.line((0, b), (0.88, b + 0.88 * s), color=STRONTIUM, width=0.6)
        ages.append(ga(s))
        ring(c, a.at(0.25 + 0.16 * (k % 5), ages[-1]), STRONTIUM, r=0.08, width=1.2)
    inside = sum(abs(t - 4.573) <= 0.284 for t in ages)
    assert 3.6 < min(ages) and max(ages) < 5.4, (inside, min(ages), max(ages))
    for _, x, y, hollow in st:
        spot(c, p.at(x, y), INK, 0.075)
    c.segment(a.at(0.06, 4.573 - 0.284), a.at(0.06, 4.573 + 0.284), color=RED, width=3.0, layer=MARK)
    words(c, 11.75, 0.65, "red: 4.57 $\\pm$ 0.28", color=RED)
    words(c, W - 0.1, 0.2, "model", pos="left", color=GREY)


@figure("e4-07-narrow-and-wide", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two graphs with the same axes. Left: six points of one meteorite between 0.48 and 0.79, and a shaded fan that is wide at the upright axis; the age is 5.1 with a doubt of 1.2 thousand million years. Right: all fourteen points from 0.21 to 0.79, and a narrow fan; the age is 4.57 with a doubt of 0.28.")
def narrow(c):
    """E4, Chapter 7, fig:wcl-narrow."""
    page(c, FULL, 3.0)
    st, _ = fourteen()
    for k, (part, title, say) in enumerate(((st[:6], "six samples", "5.1 $\\pm$ 1.2 Ga"), (st, "fourteen samples", "4.57 $\\pm$ 0.28 Ga"))):
        s, b, us, ub, sc, m = best([q[1] for q in part], [q[2] for q in part])
        n = len(part)
        p = Plot(c, (1.35 + 6.75 * k, 1.1, 6.35 + 6.75 * k, 6.5), (0, 0.9), (0.68, 0.76))
        xs = np.linspace(0, 0.88, 45)
        band = [math.sqrt(sc * sc / n + (us * (x - m)) ** 2) for x in xs]
        p.field([(x, b + s * x + w) for x, w in zip(xs, band, strict=True)] + [(x, b + s * x - w) for x, w in reversed(list(zip(xs, band, strict=True)))], tint(STRONTIUM, 0.8))
        p.axes((0, 0.2, 0.4, 0.6, 0.8), (0.68, 0.70, 0.72, 0.74, 0.76), XR, YR, fy="{:.2f}")
        p.line((0, b), (0.88, b + 0.88 * s), color=STRONTIUM, width=1.6)
        for _, x, y, hollow in part:
            spot(c, p.at(x, y), INK, 0.075)
        u = ga(s + us) - ga(s)
        assert (round(ga(s), 1), round(u, 1)) == (5.1, 1.2) if n == 6 else (round(ga(s), 2), round(u, 2)) == (4.57, 0.28), (ga(s), u)
        words(c, 3.85 + 6.75 * k, 7.3, rf"\textbf{{{title}}}")
        words(c, *p.at(0.86, 0.69), say, pos="left")


@figure("e4-07-check-read-an-isochron", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Squared paper with four open rings on a straight line. Rubidium runs from 0 to 5, strontium from 0.70 to 0.84. The rings lie at 0.3, 1.5, 3.0 and 4.5, and the line is drawn as far as the upright axis.")
def read(c):
    """E4, Chapter 7, fig:wcl-check-isochron."""
    page(c, FULL, 3.0)
    p = Plot(c, (1.35, 1.1, 12.9, 6.9), (0, 5), (0.70, 0.84))
    for k in range(1, 15):
        p.line((0, 0.70 + k / 100), (5, 0.70 + k / 100), color=PALE, width=0.4 if k % 2 else 0.8)
    for k in range(1, 11):
        p.line((k / 2, 0.70), (k / 2, 0.84), color=PALE, width=0.4 if k % 2 else 0.8)
    p.axes(range(6), [0.70 + 0.02 * k for k in range(8)], XR, YR, fy="{:.2f}")
    s = 0.0286
    p.line((0, 0.704), (4.7, 0.704 + 4.7 * s), color=STRONTIUM, width=1.6)
    for x, y in ((0.3, 0.7126), (1.5, 0.7469), (3.0, 0.7898), (4.5, 0.8327)):
        assert abs(0.704 + s * x - y) < 1e-4
        ring(c, p.at(x, y), INK, r=0.11)


@figure("e4-07-problem-five-minerals", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Squared paper with five open rings and their names, without a line: apatite at 0.02 and 0.703, plagioclase at 0.15 and 0.708, K-feldspar at 1.6 and 0.764, muscovite at 4.0 and 0.855, and biotite at 8.0 and 0.907.")
def gneiss(c):
    """E4, Chapter 7, fig:wcl-five-minerals."""
    page(c, FULL, 3.3)
    p = Plot(c, (1.35, 1.1, 12.9, 7.6), (0, 9), (0.68, 1.02))
    for k in range(18):
        p.line((0, 0.68 + k / 50), (9, 0.68 + k / 50), color=PALE, width=0.8 if k % 5 == 1 else 0.4)
    for k in range(1, 19):
        p.line((k / 2, 0.68), (k / 2, 1.02), color=PALE, width=0.4 if k % 2 else 0.8)
    p.axes(range(10), (0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00), XR, YR, fy="{:.2f}")
    for r in table("made-up-samples", "gneiss.csv"):
        x, y = float(r["rb87_sr86"]), float(r["sr87_sr86"])
        u, v = p.at(x, y)
        ring(c, (u, v), INK, r=0.11)
        up = r["mineral"] == "plagioclase"
        words(c, u + (0.05 if up else 0.25), v + (0.42 if up else -0.28), r["mineral"], pos="right")


@figure("e4-07-problem-two-melts-mix", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two graphs of the same six invented stones. Left: strontium-87 against rubidium-87, and the points lie on a straight line from 0.2 and 0.704 to 4.0 and 0.740. Right: the same strontium ratios against one divided by the amount of strontium, again on a straight line, from 0.0017 to 0.01.")
def mixing(c):
    """E4, Chapter 7, fig:wcl-two-melts-mix."""
    page(c, FULL, 3.0)
    data = [tuple(float(r[k]) for k in ("percent_of_melt_A", "strontium_ppm", "rb87_sr86", "sr87_sr86")) for r in table("made-up-samples", "mixing.csv")]
    p = Plot(c, (1.35, 1.1, 6.35, 6.5), (0, 4.4), (0.70, 0.745))
    q = Plot(c, (8.1, 1.1, 13.1, 6.5), (0, 0.011), (0.70, 0.745))
    p.axes(range(5), (0.70, 0.71, 0.72, 0.73, 0.74), XR, YR, fy="{:.2f}")
    q.axes((0, 0.004, 0.008), (0.70, 0.71, 0.72, 0.73, 0.74), "1 divided by Sr in g/t", YR, fy="{:.2f}")
    for frame, col in ((p, 2), (q, None)):
        xs = [r[2] if col else 1 / r[1] for r in data]
        s, b, *_ = best(xs, [r[3] for r in data])
        frame.line((xs[0], b + s * xs[0]), (xs[-1], b + s * xs[-1]), color=GREY, width=1.0)
        for x, r in zip(xs, data, strict=True):
            assert abs(b + s * x - r[3]) < 1.5e-4, (x, r)
            ring(c, frame.at(x, r[3]), INK, r=0.1)
        for r, name in ((data[0], "melt A"), (data[-1], "melt B")):
            u, v = frame.at(r[2] if col else 1 / r[1], r[3])
            words(c, u + (0.55 if name == "melt A" else -0.2), v + (-0.02 if name == "melt A" else 0.05), name, pos="right" if name == "melt A" else "left")


@figure("e4-07-summary-line-start-event", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A straight line through four open rings. A red ring marks the start, where the line meets the upright axis. A triangle under the line shows the slope, which is the age. Beside the graph a card names the event: a melt sets, a rock cools, or a life ends.")
def summary(c):
    """E4, Chapter 7, fig:wcl-summary."""
    page(c, FULL, 3.0)
    p = Plot(c, (0.6, 0.8, 7.9, 6.7), (0, 4), (0, 4))
    p.axes((), (), "mother", "daughter")
    f = lambda x: 0.7 + 0.72 * x  # noqa: E731
    p.line((0, f(0)), (3.9, f(3.9)), color=STRONTIUM, width=2.0)
    p.line((0, f(0)), (3.9, f(0)), color=GREY, width=1.0, dash="dashed")
    p.line((1.9, f(1.9)), (3.0, f(1.9)), color=MELT, width=1.6)
    p.line((3.0, f(1.9)), (3.0, f(3.0)), color=MELT, width=1.6)
    for x in (0.5, 1.4, 2.4, 3.6):
        ring(c, p.at(x, f(x)), INK, r=0.11)
    c.circle(p.at(0, f(0)), 0.17, color=RED, fill="white", width=2.0, layer=MARK)
    for k, (head, text, color) in enumerate((("The line", ["one stone, one time,", "one start"], STRONTIUM), ("The start", ["read it at the axis,", "do not guess it"], RED), ("The slope", ["$t = \\ln(1+s)/\\lambda$"], MELT), ("The event", ["growth, cooling,", "the end of a life"], LEAF))):
        y = 6.75 - 1.72 * k
        c.segment((8.35, y + 0.25), (8.35, y - 0.75), color=color, width=3.0)
        bold(c, 8.6, y, head, pos="right", color=color)
        lines(c, 8.6, y - 0.5, text, step=0.46)
