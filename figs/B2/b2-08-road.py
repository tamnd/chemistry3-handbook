"""B2, Chapter 8, Section 5, the wrong idea, the data lab and the summary: what comes into the circle and what leaves it."""

from _b2_08 import (ACCENT, ELECTRON, FAT, FULL, GREY, LABEL, RIGHT, SMALL, SUGAR, WRONG, bar, carbon, chain, cross, cut_line, figure, heats,
                    lines, mol, page, pair, panel, road, say, tray)
from _b2_ideas import box, link
from _b2_map import HEIGHT, WIDTH, Map
from _b2_plot import Plot


def circle(c, x, y, r, color=RIGHT, width=2.0, n=4):
    for k in range(n):
        road(c, x, y, r, 128 - 360 / n * k, 128 - 360 / n * (k + 0.84), color, width)


def row(c, x, y, n, color=SUGAR, r=0.13, gap=0.36):
    """n carbon atoms side by side with the middle at (x, y)."""
    p = [(x + gap * (k - (n - 1) / 2), y) for k in range(n)]
    for a, b in zip(p, p[1:], strict=False):
        c.segment((a[0] + r, y), (b[0] - r, y), color=color, width=1.1)
    for q in p:
        c.circle(q, r, fill=color, color=color, width=0.8)


@figure("b2-08-no-net-road", size=(FULL, 2.6), kind="mechanism",
        alt="A circle. At the top oxaloacetate with four carbon atoms and an acetyl group with two become six. On the way round two carbon atoms leave as carbon dioxide. Four come back. Beside it the count: four and two and minus two are four.")
def no_road(c):
    page(c, FULL, 2.6)
    X, Y, R = 4.6, 3.1, 1.85
    circle(c, X, Y, R, RIGHT, 2.4)
    row(c, X, Y + R + 0.75, 4)
    say(c, X, Y + R + 1.15, "helper: 4", size=SMALL, color=SUGAR)
    pair(c, 0.95, 4.9, 0.18)
    say(c, 0.95, 5.35, "acetyl: 2", size=SMALL, color=ACCENT)
    c.arrow((1.6, 4.75), (3.1, 4.25), color=ACCENT, width=1.8)
    for k, y in enumerate((3.6, 2.3)):
        c.arrow((X + R + 0.15, y - 0.05), (X + R + 1.1, y - 0.05), color=GREY, width=1.6)
        c.circle((X + R + 1.4, y - 0.05), 0.15, fill=GREY, color=GREY, width=0.8)
        say(c, X + R + 1.65, y - 0.05, r"$\mathrm{CO_2}$", "right", size=SMALL)
    row(c, X, Y, 6, "#4B5563", gap=0.38)
    say(c, X, Y - 0.45, "6 on the way", size=SMALL, color="mutedtext")
    panel(c, 9.2, 0.6, 13.3, 5.9, "one turn")
    for k, (a, b) in enumerate((("helper", "4"), ("acetyl group", "+ 2"), (r"two $\mathrm{CO_2}$", "$-$ 2"), ("helper", "4"))):
        y = 4.85 - 0.95 * k - (0.15 if k == 3 else 0)
        say(c, 9.5, y, a, "right")
        say(c, 12.9, y, b, "left")
    c.segment((9.5, 2.35), (12.95, 2.35), width=0.9)


@figure("b2-08-glycerol-can", size=(FULL, 2.3), kind="mechanism",
        alt="On the left two molecules of fat, each with a glycerol of three carbon atoms and three long tails. The two glycerols go on as three and three carbon atoms and become one glucose with six. The six tails go another way, to acetyl groups.")
def glycerol(c):
    page(c, FULL, 2.3)
    for y in (4.4, 2.6):
        for j in range(3):
            v = y + 0.36 * (1 - j)
            c.path([(1.5 + 0.21 * k, v - (0.06 if k % 2 else -0.06)) for k in range(17)], color=FAT, width=1.1)
            c.segment((1.2, v), (1.5, v + 0.06), color=GREY, width=1.0)
            c.circle((1.2, v), 0.13, fill=SUGAR, color=SUGAR, width=0.8)
        c.segment((1.2, y - 0.36), (1.2, y + 0.36), color=SUGAR, width=1.4)
    say(c, 2.9, 5.4, "two fats", size=SMALL, color="mutedtext")
    c.arrow((5.4, 4.1), (7.0, 4.6), color=SUGAR, width=2.0)
    for x in (7.95, 9.45):
        row(c, x, 4.75, 3)
    say(c, 8.7, 5.4, "two glycerols", size=SMALL, color=SUGAR)
    c.arrow((10.2, 4.75), (10.95, 4.75), color=SUGAR, width=2.0)
    row(c, 12.05, 4.75, 6, gap=0.33)
    say(c, 12.05, 5.4, "one glucose", size=SMALL, color=SUGAR)
    c.arrow((5.4, 3.0), (7.0, 2.4), color=FAT, width=2.0)
    for j in range(3):
        for i in range(2):
            c.path([(7.4 + 2.0 * i + 0.11 * k, 2.6 - 0.3 * j - (0.05 if k % 2 else -0.05)) for k in range(17)], color=FAT, width=1.0)
    say(c, 9.35, 1.4, "six tails: acetyl groups", size=SMALL, color=FAT)
    say(c, 6.73, 0.5, "each disc is a carbon atom of a glycerol: 3 of the 51 in the fat", size=SMALL, color="mutedtext")


@figure("b2-08-map-fats", size=(WIDTH, HEIGHT), kind="map",
        alt="The map of metabolism. The street from fatty acids to the acetyl group and the street from there to the ketone bodies are in strong colour. The streets of the earlier chapters are thin and dark, all others are pale. No arrow leads from the acetyl group back to pyruvate.")
def the_map(c):
    page(c, WIDTH, HEIGHT)
    Map(c, lit=("fats", "ketones"), seen=("food", "glycolysis", "fermentation", "to-acetyl", "circle"), here="acetyl")


@figure("b2-08-check-no-road", size=(FULL, 2.0), kind="map",
        alt="A circle in the middle. Four molecules arrive: A an acetyl group with two carbon atoms, B a propionyl group with three, C pyruvate with three, D malate with four.")
def check(c):
    page(c, FULL, 2.0)
    X, Y, R = 6.73, 2.55, 1.35
    circle(c, X, Y, R)
    row(c, X, Y + 0.15, 4, gap=0.33)
    say(c, X, Y - 0.35, "helpers", size=SMALL, color=SUGAR)
    for t, name, n, x, y, side in (("A", "acetyl group", 2, 2.4, 3.9, -1), ("B", "propionyl group", 3, 2.4, 1.5, -1), ("C", "pyruvate", 3, 11.0, 3.9, 1), ("D", "malate", 4, 11.0, 1.5, 1)):
        row(c, x, y, n, "#4B5563")
        say(c, x, y - 0.42, f"{t}: {name}", size=SMALL)
        c.arrow((x - 1.1 * side, y - (0.1 if y > 2 else -0.1)), (X + 1.5 * side, Y + (0.55 if y > 2 else -0.5)), color=GREY, width=1.4)


@figure("b2-08-error-fat-becomes-sugar", size=(FULL, 2.3), kind="map",
        alt="Left, a box with fat, an arrow to a box with glucose, and a cross on the arrow. Right, the count: two carbon atoms go into a circle, two leave as carbon dioxide, and none is left for glucose.")
def error(c):
    page(c, FULL, 2.3)
    panel(c, 0.15, 0.2, 6.0, 5.6, "what many people draw")
    a = box(c, 1.55, 3.2, 1.9, 0.9, "fat", FAT)
    b = box(c, 4.6, 3.2, 1.9, 0.9, "glucose", SUGAR)
    link(c, a, b, colour=WRONG, width=2.2)
    cross(c, 3.05, 3.2, 0.28)
    panel(c, 6.25, 0.2, 13.3, 5.6, "what the count says")
    X, Y = 9.9, 3.1
    circle(c, X, Y, 1.1)
    pair(c, 7.35, 3.9, 0.18)
    c.arrow((7.85, 3.8), (8.75, 3.5), color=ACCENT, width=1.6)
    say(c, 7.35, 4.35, "2 in", size=SMALL, color=ACCENT)
    for y in (3.45, 2.75):
        c.arrow((11.15, y), (11.8, y), color=GREY, width=1.4)
        c.circle((12.05, y), 0.14, fill=GREY, color=GREY, width=0.8)
    say(c, 12.05, 4.0, "2 out", size=SMALL, color="mutedtext")
    row(c, X, Y, 4, gap=0.31)
    say(c, 9.8, 1.2, "4 before, 4 after: none for glucose")


@figure("b2-08-two-ways-to-count", size=(FULL, 2.9), kind="graph",
        alt="Two graphs for seven fatty acids. Left, the measured heat of burning against the number of carbon atoms, as filled dots from 4800 at 8 to 12574 kilojoules per mole at 20, with a straight line through the acids with 8, 12, 16 and 20. Right, the distance from this line in kilojoules per mole. The acid with 10 lies 10.5 below, the one with 14 lies 5.4 below and the one with 18 lies 5.7 above.")
def two(c):
    page(c, FULL, 2.9)
    data = heats()
    seen = [d for d in data if d[0] % 4 == 0]
    m = sum(n for n, _ in seen) / 4
    k = sum((n - m) * h for n, h in seen) / sum((n - m) ** 2 for n, _ in seen)
    a = sum(h for _, h in seen) / 4 - k * m
    miss = {n: h - (a + k * n) for n, h in data}
    assert abs(k - 648.1) < 0.05 and [round(miss[n], 1) for n in (10, 14, 18)] == [-10.5, -5.4, 5.7]
    p = Plot(c, (1.8, 1.3, 7.1, 6.3), (6, 21), (3, 13))
    p.axes(range(8, 21, 4), range(3, 14, 2), "carbon atoms", "heat of burning, MJ/mol", grid=True)
    p.points((6.5, 20.5), [(a + k * n) / 1000 for n in (6.5, 20.5)], GREY, 0.9)
    q = Plot(c, (8.9, 1.3, 13.0, 6.3), (6, 21), (-15, 15))
    q.axes(range(8, 21, 4), range(-15, 16, 5), "carbon atoms", "miss, kJ/mol", grid=True)
    q.level(0, color=GREY, dash="solid")
    for n, h in data:
        hidden = n % 4
        p.dots([n], [h / 1000], 2.0, LABEL if hidden else ELECTRON)
        q.dots([n], [miss[n]], 2.0, LABEL if hidden else ELECTRON)
        if hidden:
            say(c, q.u(n) + (0.17 if n < 18 else -0.17), q.v(miss[n]), ("$-$" if miss[n] < 0 else "+") + f"{abs(miss[n]):.1f}", "right" if n < 18 else "left", size=SMALL)
    for j, (t, ink) in enumerate((("made the line", ELECTRON), ("hidden at first", LABEL))):
        c.point((2.2, 5.85 - 0.45 * j), color=ink, r=2.0)
        say(c, 2.4, 5.85 - 0.45 * j, t, "right", size=SMALL)


@figure("b2-08-summary-fats", size=(FULL, 3.4), kind="mechanism",
        alt="Five panels. Store: a short bar for wet glycogen and a long one for fat tissue. Four acts: a chain with a cut beside its second C=O, a square and a round tray. Count: seven cuts, eight pairs, 106 ATP. Travellers: from the liver to the brain, and a cross on the way back in the liver. No road back: two carbon atoms go into a circle and two leave.")
def summary(c):
    page(c, FULL, 3.4)
    panel(c, 0.15, 5.0, 4.4, 8.45, "store: 8.1")
    for y, w, t, ink in ((7.3, 0.45, "wet glycogen", SUGAR), (6.0, 3.3, "fat tissue", FAT)):
        say(c, 0.5, y + 0.38, t, "right", size=SMALL)
        bar(c, (0.55, y - 0.3), (0.55 + w, y + 0.08), ink, 0.6)
    panel(c, 4.6, 5.0, 13.3, 8.45, "four acts: 8.2")
    d = chain(c, 8.4, 6.75, 8, b=0.55, keto=3)
    cut_line(c, d, 2, 0.5)
    for x, sq in ((10.7, True), (11.5, False)):
        tray(c, x, 7.4, True, sq, 0.27, "")
    say(c, 12.3, 7.4, r"$\mathrm{H_2O}$", size=SMALL)
    say(c, 8.95, 5.45, "take two H, add water, take two H, cut", size=SMALL)
    panel(c, 0.15, 0.2, 4.4, 4.8, "count: 8.3")
    for k in range(8):
        pair(c, 0.68 + 0.46 * k, 3.3, 0.1)
        if k:
            c.segment((0.45 + 0.46 * k, 3.0), (0.45 + 0.46 * k, 3.6), color=WRONG, width=1.0)
    lines(c, 2.28, 2.3, ["7 cuts, 8 pairs", r"$80 + 28 - 2 = 106$ ATP"], size=SMALL, line=0.6)
    panel(c, 4.6, 0.2, 8.85, 4.8, "travellers: 8.4")
    b = box(c, 5.65, 1.2, 1.6, 0.7, "liver", FAT)
    e = box(c, 7.8, 1.2, 1.6, 0.7, "brain", ELECTRON)
    link(c, b, e, colour=WRONG, width=1.8)
    pair(c, 5.25, 3.3, 0.14)
    pair(c, 6.0, 3.3, 0.14)
    c.arrow((5.62, 2.95), (5.62, 1.75), color=ACCENT, width=1.5)
    c.arrow((7.8, 1.75), (7.8, 2.95), color=ACCENT, width=1.5)
    pair(c, 7.42, 3.3, 0.14)
    pair(c, 8.17, 3.3, 0.14)
    panel(c, 9.05, 0.2, 13.3, 4.8, "no road back: 8.5")
    circle(c, 11.15, 2.5, 0.85, width=1.8)
    say(c, 11.15, 2.5, "4", color=SUGAR)
    pair(c, 9.5, 3.2, 0.14)
    c.arrow((9.85, 3.1), (10.35, 2.9), color=ACCENT, width=1.4)
    for y in (2.75, 2.25):
        c.arrow((12.1, y), (12.5, y), color=GREY, width=1.2)
        c.circle((12.75, y), 0.12, fill=GREY, color=GREY, width=0.8)
    say(c, 11.15, 0.95, "2 in, 2 out", size=SMALL)
