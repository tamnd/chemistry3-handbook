"""P10, Chapter 8: a limit far above the trace, and the crowd that takes the trace along."""

from _p10_inv import BLUE, FULL, GREEN, GREY, HOT, INK, WATER, YELLOW, Plot, beaker, bold, card, dot, figure, ion, logs, math, np, page, sci, spread, tint, words

NA = 6.02214076e23
KSP = 1.1e-10
ACTIVE = 1000 * 12.751 * 86400 / math.log(2)          # atoms of barium-140 behind 1 kBq
TRACE = ACTIVE / NA / 0.010                           # mol/L in 10 mL


def anion(c, x, y, r=0.13):
    """Sulfate: a small yellow square on its corner."""
    c.polygon([(x - r, y), (x, y + r), (x + r, y), (x, y - r)], fill="#F2D675", color=YELLOW, width=0.7)


@figure("p10-08-too-dilute-to-fall", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="An upright scale of concentration from ten to the minus 14 to ten to the minus 4 mole per litre. A blue bar at 1.0 times ten to the minus 5: here barium sulfate begins to fall in pure water. A green bar at 1.1 times ten to the minus 8: here with sulfate. An orange dot far below at 2.6 times ten to the minus 13: the trace. Arrows say 40 million times and 40 thousand times.")
def dilute(c):
    """P10, Chapter 8, fig:inv-too-dilute."""
    pure, more = math.sqrt(KSP), KSP / 0.01
    assert abs(TRACE / 2.6e-13 - 1) < 0.02 and abs(pure / 1.05e-5 - 1) < 0.01
    assert 3.9e7 < pure / TRACE < 4.1e7 and 4.1e4 < more / TRACE < 4.3e4
    page(c, FULL, 3.3)
    f = Plot(c, (1.6, 0.4, 13.2, 7.7), (0, 10), (-14, -4))
    f.axes(ylabel="barium in the water, mol/L", bottom=False)
    logs(f, range(-14, -3))
    for v, hue, a, b in ((pure, BLUE, "in pure water barium sulfate falls above this line,", sci(pure) + " mol/L"), (more, GREEN, "with 0.01 mol/L of sulfate above this one,", sci(more) + " mol/L")):
        x, y = f.at(0, math.log10(v))
        c.segment((x, y), (12.9, y), color=hue, width=2.4)
        words(c, 5.0, y - 0.32, a, color=hue, pos="right")
        words(c, 5.0, y - 0.78, b, color=hue, pos="right")
    x, y = f.at(1.0, math.log10(TRACE))
    dot(c, x, y, color=HOT, r=0.16)
    words(c, 5.0, y + 0.08, "the trace: 1 kBq of barium-140 in 10 mL,", color=HOT, pos="right")
    words(c, 5.0, y - 0.38, sci(TRACE) + " mol/L", color=HOT, pos="right")
    for u, v, s in ((2.35, pure, "40 million"), (2.9, more, "40 thousand")):
        top = f.at(0, math.log10(v))[1]
        c.segment((u, y + 0.25), (u, top - 0.05), color=GREY, width=0.9)
        c.arrow((u, top - 0.4), (u, top - 0.05), color=GREY, width=0.9)
    y1 = f.at(0, -6.6)[1]
    words(c, 2.5, y1, "40 million", pos="right", color=GREY)
    words(c, 2.5, y1 - 0.42, "times", pos="right", color=GREY)
    y2 = f.at(0, -10.2)[1]
    words(c, 3.05, y2, "40 thousand", pos="right", color=GREY)
    words(c, 3.05, y2 - 0.42, "times", pos="right", color=GREY)


def lattice(c, x, y, cols, rows, hot, step=0.44, guest=0.17):
    """A piece of a crystal with metal ions and sulfate in turn. `hot` names the places of the marked ions."""
    n = 0
    for j in range(rows):
        for i in range(cols):
            p = (x + step * i, y + step * j)
            if (i + j) % 2:
                anion(c, *p, r=0.15)
            else:
                ion(c, *p, r=guest if n in hot else 0.17, hot=n in hot)
                n += 1
    return n


@figure("p10-08-a-crowd-takes-it-along", size=(FULL, 2.9), aspect="auto", kind="particles",
        alt="Two fields of water. Left: three orange marked barium ions far from each other among yellow sulfate ions, and nothing grows. Right: a crystal at the bottom from grey barium ions and sulfate in turn, with three orange ions at places of the grey ones, and one orange ion and four grey ones still in the water.")
def crowd(c):
    """P10, Chapter 8, fig:inv-crowd."""
    page(c, FULL, 2.9)
    rng = np.random.default_rng(6)
    for k, (head, foot) in enumerate((("the trace by itself", "no crystal, for they do not meet"), ("with plain barium", "the crystal takes both kinds"))):
        x0, x1 = 0.1 + 6.78 * k, 6.55 + 6.78 * k
        c.polygon([(x0, 1.0), (x1, 1.0), (x1, 6.5), (x0, 6.5)], fill=WATER, color=INK, width=1.0, layer=1)
        words(c, (x0 + x1) / 2, 6.95, bold(head))
        words(c, (x0 + x1) / 2, 0.45, foot)
        if k == 0:
            hot = [(x0 + 1.2, 5.3), (x0 + 5.3, 4.4), (x0 + 2.4, 2.0)]
            for p in hot:
                ion(c, *p, hot=True)
            for p in spread(rng, (x0 + 0.35, 1.35, x1 - 0.35, 6.15), 16, 0.8, hot):
                anion(c, *p)
        else:
            assert lattice(c, x0 + 0.83, 1.3, 12, 6, {7, 18, 29}) == 36
            loose = [(x0 + 1.0, 5.5), (x0 + 3.0, 4.7), (x0 + 4.4, 5.8), (x0 + 5.9, 4.8)]
            ion(c, x0 + 2.0, 5.0, hot=True)
            for p in loose:
                ion(c, *p)
            for p in spread(rng, (x0 + 0.35, 4.3, x1 - 0.35, 6.15), 7, 0.6, [*loose, (x0 + 2.0, 5.0)]):
                anion(c, *p)


@figure("p10-08-same-element-or-a-relative", size=(FULL, 3.0), aspect="auto", kind="crystal",
        alt="Two pieces of a crystal of barium sulfate with bars below. Left: the marked barium ions have the size of the others, and the two bars, plain and marked, are equally long. Right: the radium ions are a little larger than the barium ions, and the bar of the radium has another length than the bar of the barium. The bars are invented.")
def relative(c):
    """P10, Chapter 8, fig:inv-same-or-relative."""
    page(c, FULL, 3.0)
    for k, (head, rows) in enumerate((("barium with barium", (("plain", 0.75, GREY), ("marked", 0.75, HOT))), ("radium with barium", (("barium", 0.75, GREY), ("radium", 0.86, HOT))))):
        x0 = 0.1 + 6.78 * k
        card(c, x0, 0.08, x0 + 6.45, 7.55)
        words(c, x0 + 3.22, 7.15, bold(head))
        lattice(c, x0 + 0.87, 3.3, 11, 7, {6, 17, 28} if k == 0 else {6, 17, 28}, step=0.47, guest=0.17 if k == 0 else 0.205)
        words(c, x0 + 0.3, 2.55, "share that is in the solid", pos="right", color=GREY)
        for j, (name, v, hue) in enumerate(rows):
            y = 1.9 - 0.62 * j
            words(c, x0 + 1.65, y, name, pos="left")
            c.polygon([(x0 + 1.85, y - 0.18), (x0 + 6.15, y - 0.18), (x0 + 6.15, y + 0.18), (x0 + 1.85, y + 0.18)], fill="white", color=GREY, width=0.7, layer=1)
            c.polygon([(x0 + 1.85, y - 0.18), (x0 + 1.85 + 4.3 * v, y - 0.18), (x0 + 1.85 + 4.3 * v, y + 0.18), (x0 + 1.85, y + 0.18)], fill=hue if hue == HOT else tint(GREY, 0.4), color=None, layer=1)
        words(c, x0 + 6.15, 0.55, "equal" if k == 0 else "similar, not equal", pos="left", color=INK)
        words(c, x0 + 0.3, 0.55, "invented", pos="right", color=GREY)


@figure("p10-08-price-of-a-carrier", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Two dishes and three rows of numbers. Without a carrier the dish looks empty, with a carrier a white heap lies in it. Decays per second: 1000 and 1000. Mass of the barium: 0.37 picogram and 20 milligrams. Decays per second in one gram: 2.7 times ten to the 15 and 5 times ten to the 4.")
def price(c):
    """P10, Chapter 8, fig:inv-price."""
    mass = ACTIVE / NA * 139.91
    assert abs(mass / 0.37e-12 - 1) < 0.02 and abs(1000 / mass / 2.7e15 - 1) < 0.02
    assert 5.3e10 < 0.020 / mass < 5.6e10
    page(c, FULL, 2.8)
    for x, head in ((6.9, "without a carrier"), (11.2, "with a carrier")):
        words(c, x, 6.7, bold(head))
        c.path([(x - 1.35, 5.2), (x - 1.2, 4.6), (x + 1.2, 4.6), (x + 1.35, 5.2)], color=INK, width=1.6)
    heap = [(11.2 + u, 4.64 + 0.62 * math.exp(-((u / 0.6) ** 2)) - 0.02) for u in np.linspace(-1.1, 1.1, 40)]
    c.polygon([*heap, (12.3, 4.64), (10.1, 4.64)], fill="#F3F4F6", color=GREY, width=1.0)
    for y, s, a, b in ((3.55, "decays in each second", "1000", "1000"), (2.2, "mass of the barium", "0.37 pg", "20 mg"), (0.85, "decays per second in one gram", sci(1000 / mass), "$5 \\times 10^{4}$")):
        c.segment((0.2, y + 0.65), (13.2, y + 0.65), color="#D1D5DB", width=0.8)
        words(c, 0.3, y, s, pos="right")
        words(c, 6.9, y, bold(a) if y > 3 else a)
        words(c, 11.2, y, bold(b) if y > 3 else b)
    for y, s in ((3.55, "the same"), (2.2, "more"), (0.85, "less")):
        c.arrow((8.4, y), (9.75, y), color=GREY, width=1.3)
        words(c, 9.05, y + 0.27, s, color=GREY, size="footnotesize")


@figure("p10-08-check-falls-or-stays", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Four beakers of water with a list above each. A: trace of barium-140 and much sulfate. B: trace, 20 milligrams of plain barium, and much sulfate. C: trace and 20 milligrams of plain barium, no sulfate. D: trace, much sulfate, and a solid of silver chloride. The drawing does not show what happens to the trace.")
def falls(c):
    """P10, Chapter 8, fig:inv-check-falls."""
    page(c, FULL, 2.8)
    lists = (("A", "much sulfate", ""), ("B", "20 mg plain barium", "much sulfate"), ("C", "20 mg plain barium", "no sulfate"), ("D", "much sulfate", "solid silver chloride"))
    for k, (name, one, two) in enumerate(lists):
        m = 1.7 + 3.35 * k
        words(c, m, 6.75, bold(name), size="large")
        for j, s in enumerate(("the trace", one, two)):
            if s:
                words(c, m, 6.1 - 0.48 * j, s, color=HOT if j == 0 else INK, size="footnotesize" if k else "footnotesize")
        c.arrow((m, 4.7), (m, 4.1), color=GREY, width=1.5)
        beaker(c, m - 1.1, 0.35, 2.2, 3.3, level=0.72)
        words(c, m, 1.6, "?", size="Large", color=GREY)
