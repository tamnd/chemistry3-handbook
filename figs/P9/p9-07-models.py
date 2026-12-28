"""P9, Chapter 7: curves computed from the formulas of the chapter. Each has the word "model" beside it. Each number in an alt text is asserted here."""

from _p9_07 import (
    BACK, FULL, GIVER, GREY, INK, R0, SPIN, TAKER, WRONG, Plot, arrow, bold, distance, figure, lines, math, np, page, share, table, tint, words,
)



@figure("p9-07-third-power-twice", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Three pairs of bars for the distances one and two. The distance goes from 1 to 2. The pull goes from 1 to one eighth. The rate, which is the pull times itself, goes from 1 to one sixty-fourth.")
def third(c):
    """P9, Chapter 7, fig:rul-third-power-twice."""
    page(c, 2.5)
    for k, (name, text, value, label, color) in enumerate((("distance", "$r$", 2.0, "2", GREY), ("pull", "$1/r^{3}$", 1 / 8, "1/8", GIVER), ("rate", "$(1/r^{3})^{2} = 1/r^{6}$", 1 / 64, "1/64", TAKER))):
        x = 1.0 + 4.5 * k
        high = 3.4 if k else 1.7
        words(c, x + 1.1, 5.85, bold(name), color=color)
        words(c, x + 1.1, 5.4, text)
        c.segment((x - 0.2, 1.1), (x + 2.4, 1.1), color=INK, width=0.9)
        for j, v in enumerate((1.0, value)):
            u, h = x + 1.25 * j, 1.1 + high * v
            c.polygon([(u, 1.1), (u + 0.95, 1.1), (u + 0.95, h), (u, h)], fill=tint(color, 0.45), color=color, width=1.0)
            words(c, x + 1.25 * j + 0.47, 1.1 + high * v + 0.27, "1" if j == 0 else label)
            words(c, x + 1.25 * j + 0.47, 0.75, ("near", "far")[j], color=GREY)
        if k < 2:
            arrow(c, (x + 2.65, 3.0), (x + 3.95, 3.0))
            words(c, x + 3.3, 3.35, ("cube", "square")[k])
    assert (1 / 8) ** 2 == 1 / 64


def frame(c, top=6.0, xs=(0, 14), r0=R0, xlabel="distance $r$, nm", left=1.3, right=13.0, xticks=(0, 2, 4, 6, 8, 10, 12, 14)):
    f = Plot(c, (left, 1.2, right, top), xs, (0, 1.04))
    f.axes(xticks, (0, 0.25, 0.5, 0.75, 1), xlabel, "share $\\Phi_{\\mathrm{T}}$")
    x = np.linspace(max(xs[0], 0.01), xs[1], 400)
    f.curve(x, share(x, r0), INK, 2.0)
    return f


@figure("p9-07-sixth-power-curve", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The share that jumps against the distance from 0 to 14 nanometres. The curve is flat near one up to about 4, falls steeply, is one half at 5.85 and is flat near zero from about 9 on. Dots at one half, one and two times the distance of one half have the shares 0.98, 0.50 and 0.02.")
def curve(c):
    """P9, Chapter 7, fig:rul-curve. The moving form is interactive/sixth-power-curve."""
    page(c, 2.9)
    f = frame(c)
    f.curve((R0, R0), (0, 0.5), GREY, 0.9, "dashed")
    f.curve((0, R0), (0.5, 0.5), GREY, 0.9, "dashed")
    for k, text, dx, dy, pos in ((0.5, "half the distance: 0.98", 0.2, 0.2, "right"), (1, "at $R_0$: one half", 0.25, 0.1, "right"), (2, "twice: 0.02", 0.1, 0.4, "center")):
        s = float(share(k * R0, R0))
        assert abs(s - {0.5: 0.98, 1: 0.5, 2: 0.02}[k]) < 0.006
        f.mark(k * R0, s, TAKER, full=False)
        f.text(k * R0, s, text, pos, dx=dx, dy=dy)
    f.text(R0, 0, "$R_0$ = 5.85 nm", "right", dx=0.12, dy=0.28, color=GREY)
    f.text(9.6, 0.75, "model", color=GREY)


@figure("p9-07-all-or-nothing", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The share against the distance in units of the Förster distance from 0 to 2.2, with three zones. Up to 0.7 nearly all jumps, 0.89 and more. From 1.4 on nearly nothing jumps, 0.12 and less. The zone between them is shaded and has the words: here the ruler reads.")
def zones(c):
    """P9, Chapter 7, fig:rul-all-or-nothing."""
    page(c, 2.8)
    f = frame(c, 5.9, (0, 2.2), 1.0, "distance in units of $R_0$", xticks=(0, 0.35, 0.7, 1, 1.4, 1.8, 2.2))
    assert round(float(share(0.7, 1)), 2) == 0.89 and round(float(share(1.4, 1)), 2) == 0.12
    a, b = f.at(0.7, 0), f.at(1.4, 1.04)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(TAKER, 0.85), color=None, layer=BACK)
    for x in (0.7, 1.4):
        f.curve((x, x), (0, 1.04), TAKER, 0.9, "dashed")
    lines(c, f.at(0.35, 0)[0], 3.6, (bold("nearly all"), "jumps"), color=GIVER)
    lines(c, f.at(1.18, 0)[0], 5.3, (bold("here the"), bold("ruler reads")), color=TAKER)
    lines(c, f.at(1.8, 0)[0], 3.6, (bold("nearly nothing"), "jumps"), color=GREY)
    f.text(0.76, 0.1, "model", "right", color=GREY)


@figure("p9-07-check-double-the-distance", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Four curves A to D of the share against the distance from 0 to 2.4 times the Förster distance. All pass through one half at 1. A is flat near one, falls steeply and is near zero at 2. B is a straight line from one at 0 to zero at 2. C comes from above one, passes one at 0.89 and is near zero at 2. D falls slowly and is still at 0.2 at 2.")
def double(c):
    """P9, Chapter 7, fig:rul-check-double."""
    page(c, 2.8)
    f = Plot(c, (1.3, 1.2, 13.0, 5.9), (0, 2.4), (0, 1.3))
    f.axes((0, 0.5, 1, 1.5, 2), (0, 0.5, 1), "distance in units of $R_0$", "share $\\Phi_{\\mathrm{T}}$")
    x = np.linspace(0.001, 2.4, 500)
    f.curve(x, share(x, 1), GIVER, 2.0)
    f.curve((0, 2), (1, 0), WRONG, 1.7, "dashed")
    low = 0.5**(1 / 6) * 1.3**(-1 / 6)
    u = np.linspace(low, 2.4, 300)
    f.curve(u, 0.5 / u**6, TAKER, 1.7, "dotted")
    f.curve(x, 1 / (1 + x**2), INK, 1.0)
    assert abs(1 / (1 + 4) - 0.2) < 1e-9 and abs((0.5) ** (1 / 6) - 0.891) < 1e-3
    f.mark(1, 0.5, INK, full=False)
    f.text(0.62, 1.07, bold("A"), color=GIVER)
    f.text(0.33, 0.73, bold("B"), color=WRONG)
    f.text(0.95, 1.2, bold("C"), color=TAKER)
    f.text(1.9, 0.31, bold("D"), color=INK)


@figure("p9-07-share-to-distance", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The curve of the share against the distance from 0 to 14 nanometres. Three arrows go in from the left at the shares 0.8, 0.5 and 0.2, meet the curve and go down to the distances 4.6, 5.9 and 7.4 nanometres.")
def back(c):
    """P9, Chapter 7, fig:rul-share-to-distance."""
    page(c, 2.9)
    f = frame(c)
    for s, want, color in ((0.8, 4.6, GIVER), (0.5, 5.9, INK), (0.2, 7.4, TAKER)):
        r = distance(s, R0)
        assert abs(r - want) <= 0.051, r
        c.path([f.at(0, s), f.at(r, s), f.at(r, 0.0)], color=color, width=1.2, dash="dashed", arrow="->")
        f.mark(r, s, color, full=False)
        f.text(r, s, f"share {s:g}: {want:g} nm", "right", dx=0.25, dy=0.12, color=color)
    f.text(11.5, 0.75, "model", color=GREY)


@figure("p9-07-where-the-ruler-is-blind", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The doubt of the distance in percent against the share from 0 to 1. The curve is a valley with a broad floor. It is 3.3 percent at the share 0.5, 5.2 percent at 0.2 and 0.8, 17.5 percent at 0.05 and 0.95, and it rises out of the picture at both ends. The two ends are shaded and marked blind.")
def blind(c):
    """P9, Chapter 7, fig:rul-blind."""
    page(c, 2.8)
    f = Plot(c, (1.3, 1.2, 13.0, 5.9), (0, 1), (0, 24))
    f.axes((0, 0.2, 0.4, 0.5, 0.6, 0.8, 1), (0, 5, 10, 15, 20), "share $\\Phi_{\\mathrm{T}}$", "doubt of the distance, percent")
    d = lambda s: 100 * 0.05 / (6 * s * (1 - s))
    end = (1 - math.sqrt(1 - 4 * 0.05 * 100 / 6 / 24)) / 2
    x = np.linspace(end, 1 - end, 400)
    f.curve(x, d(x), INK, 2.0)
    for a, b in ((0, 0.05), (0.95, 1)):
        p, q = f.at(a, 0), f.at(b, 24)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(WRONG, 0.8), color=None, layer=BACK)
    p, q = f.at(0.2, 0), f.at(0.8, 24)
    c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(GIVER, 0.92), color=None, layer=BACK)
    for s, v in ((0.05, 17.5), (0.2, 5.2), (0.5, 3.3), (0.8, 5.2), (0.95, 17.5)):
        assert abs(d(s) - v) < 0.05, d(s)
        f.mark(s, v, TAKER, full=False)
        f.text(s, v, f"{v:g}", "left" if s == 0.95 else "right" if s == 0.05 else "center", dx={0.05: 0.2, 0.95: -0.2}.get(s, 0), dy=0 if s in (0.05, 0.95) else 0.35)
    f.text(0.5, 14, bold("here the ruler is good"), color=GIVER)
    f.text(0.105, 21.5, bold("blind"), "right", color=WRONG)
    f.text(0.895, 21.5, bold("blind"), "left", color=WRONG)
    f.text(0.5, 10.8, "model, for a doubt of 0.05 in the share", color=GREY)


@figure("p9-07-check-give-the-doubt", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The curve of the share for a Förster distance of 6.0 nanometres. Three open dots A, B and C with bars of 0.04 up and down lie on it at the shares 0.15, 0.60 and 0.95.")
def doubt(c):
    """P9, Chapter 7, fig:rul-check-doubt."""
    page(c, 2.8)
    f = frame(c, 5.9, r0=6.0)
    for name, s in (("A", 0.15), ("B", 0.60), ("C", 0.95)):
        r = distance(s, 6.0)
        f.bar(r, s - 0.04, s + 0.04, TAKER)
        f.mark(r, s, TAKER, r=0.075, full=False)
        f.text(r, s, bold(name) + f"  {s:.2f}", "right", dx=0.3, dy=0.2, color=TAKER)
    assert abs(distance(0.95, 6) - 3.7) < 0.05 and abs(distance(0.6, 6) - 5.6) < 0.05 and abs(100 * 0.04 / 6 / 0.24 - 2.8) < 0.03
    f.text(11, 0.7, "$R_0$ = 6.0 nm", color=GREY)


@figure("p9-07-reach-of-four-pairs", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Eight marks on a scale from 0 to 10 nanometres. Open squares: fluorescein 5 and chlorophyll a 8. Dots: four pairs of dyes at 4.93, 5.70, 6.26 and 6.80. Rings: two pairs of proteins at 5.65 and 5.56. A band from 4.9 to 8 holds them all.")
def reaches(c):
    """P9, Chapter 7, fig:rul-reach."""
    page(c, 3.0)
    short = {"1": "Atto 550 to Atto 647N", "2": "Atto 550 to Alexa 647", "3": "Alexa 488 to Alexa 594", "4": "Alexa 488 to Atto 647N"}
    rows = [("fluorescein to fluorescein", 5.0, "square"), ("chlorophyll a to chlorophyll a", 8.0, "square")]
    rows += [(short[r["pair"]], float(r["reach_nm"]), "dot") for r in sorted(table("twenty-laboratories", "pairs.csv"), key=lambda r: float(r["reach_nm"]))]
    rows += [("EGFP to mVenus", 5.56, "ring"), ("mTurquoise2 to mVenus", 5.65, "ring")]
    assert len(rows) == 8 and min(v for _, v, _ in rows) == 4.93 and max(v for _, v, _ in rows) == 8
    f = Plot(c, (5.2, 1.2, 12.9, 7.1), (0, 10), (0, 8.2))
    f.axes((0, 2, 4, 6, 8, 10), (), "Förster distance $R_0$, nm")
    p, q = f.at(4.9, 0), f.at(8.0, 8.2)
    c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=tint(GREY, 0.88), color=None, layer=BACK)
    for k, (name, v, kind) in enumerate(rows):
        y = 7.6 - k
        words(c, 5.0, f.at(0, y)[1], name, "left")
        color = {"square": SPIN, "dot": GIVER, "ring": TAKER}[kind]
        f.mark(v, y, color, full=kind == "dot", shape="square" if kind == "square" else "dot")
        f.text(v, y, f"{v:.0f}" if kind == "square" else f"{v:.2f}", "right", dx=0.22, color=color)


@figure("p9-07-two-reaches", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Rates on a power scale from 1 to a million million per second against the distance from 0 to 8 nanometres. The curve of Förster falls slowly and crosses its level clock of 250 million per second at 5.85 nanometres. "
            "The line of the exchange falls steeply and crosses its level clock of 16,000 per second at 1.05 nanometres. Two dots lie on the line of the exchange at 0.34 and 1.02 nanometres.")
def two(c):
    """P9, Chapter 7, fig:rul-two-reaches."""
    page(c, 3.4)
    f = Plot(c, (1.6, 1.2, 13.0, 7.4), (0, 8), (1, 1e12), log=(False, True))
    f.axes((0, 1, 2, 3, 4, 5, 6, 7, 8), (1, 1e3, 1e6, 1e9, 1e12), "distance $r$, nm", "rate constant, 1/s", fy=lambda v: "1" if v == 1 else f"$10^{{{round(math.log10(v))}}}$")
    jump = lambda r: (5.85 / r) ** 6 / 4.0e-9
    swap = lambda r: 58.8e6 * np.exp(-11.5 * (r - 0.34))
    x = np.linspace(1.5, 8, 200)
    assert jump(1.5) < 1e12
    f.curve(x, jump(x), GIVER, 2.2)
    u = np.linspace(0.2, 0.34 + math.log(58.8e6) / 11.5, 50)
    f.curve(u, swap(u), SPIN, 2.2)
    fast, slow = 1 / 4.0e-9, 1 / 63.1e-6
    f.curve((0, 8), (fast, fast), GIVER, 1.0, "dashed")
    f.curve((0, 8), (slow, slow), SPIN, 1.0, "dashed")
    meet = 0.34 + math.log(58.8e6 / slow) / 11.5
    assert abs(meet - 1.05) < 0.01 and abs(jump(5.85) / fast - 1) < 1e-9 and round(fast / slow, -3) == 16000
    f.mark(5.85, fast, GIVER, full=False)
    f.mark(meet, slow, SPIN, full=False)
    for r, k in ((0.34, 58.8e6), (1.02, 22.7e3)):
        f.mark(r, k, SPIN, r=0.075)
    f.text(3.0, 4e10, bold("jump of Förster"), "right", dy=0.25, color=GIVER)
    f.text(5.85, fast, "5.85 nm", dy=0.38, dx=0.3, color=GIVER)
    f.text(1.6, fast, "clock of the glowing protein, 1/(4.0 ns)", "right", dy=-0.3, color=GIVER)
    f.text(1.15, 1e6, bold("exchange of Dexter"), "right", dx=-0.1, dy=0.1, color=SPIN)
    f.text(meet, slow, "1.05 nm", "right", dx=0.2, dy=0.28, color=SPIN)
    f.text(8, slow, "clock of the triplet, 1/(63 µs)", "left", dy=-0.3, color=SPIN)
    f.text(6.0, 30, "curves: models", color=GREY)


@figure("p9-07-problem-two-distances", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The curve of the share for a Förster distance of 6.0 nanometres with two open dots at 4 and 8 nanometres, at the shares 0.92 and 0.15. A straight dashed line joins them, and a ring stands at its middle, at 6 nanometres and 0.54.")
def mean(c):
    """P9, Chapter 7, fig:rul-problem-mean."""
    page(c, 2.8)
    f = frame(c, 5.9, r0=6.0)
    a, b = float(share(4, 6)), float(share(8, 6))
    assert (round(a, 2), round(b, 2), round((a + b) / 2, 2)) == (0.92, 0.15, 0.54)
    f.curve((4, 8), (a, b), TAKER, 1.1, "dashed")
    f.mark(4, a, TAKER, full=False)
    f.mark(8, b, TAKER, full=False)
    f.mark(6, (a + b) / 2, WRONG, r=0.13, full=False)
    f.text(4, a, "one half of the pairs", "right", dx=0.3, dy=0.15, color=TAKER)
    f.text(8, b, "the other half", "right", dx=0.25, dy=0.25, color=TAKER)
    f.text(6, (a + b) / 2, "the middle of the straight line", "right", dx=0.35, dy=0.15, color=WRONG)
    f.text(12, 0.75, "model", color=GREY)


@figure("p9-07-problem-exchange-or-dipole", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Rate constants on a power scale against the distance from 1 to 2 nanometres. Pair A has open dots at 1.2 nanometres with 1.5 times ten to the eleven and at 1.8 nanometres with 1.3 times ten to the ten. Pair B has open squares at 1.2 with 20,000 and at 1.8 with 20.")
def which(c):
    """P9, Chapter 7, fig:rul-problem-rates."""
    page(c, 2.8)
    f = Plot(c, (1.6, 1.2, 13.0, 5.9), (0.9, 2.1), (1, 1e13), log=(False, True))
    f.axes((1.0, 1.2, 1.4, 1.6, 1.8, 2.0), (1, 1e3, 1e6, 1e9, 1e12), "distance, nm", "rate constant, 1/s", fy=lambda v: "1" if v == 1 else f"$10^{{{round(math.log10(v))}}}$")
    for name, color, shape, dots in (("A", GIVER, "dot", ((1.2, 1.5e11, "$1.5\\times10^{11}$"), (1.8, 1.3e10, "$1.3\\times10^{10}$"))), ("B", TAKER, "square", ((1.2, 2.0e4, "$2.0\\times10^{4}$"), (1.8, 20, "20")))):
        for r, k, text in dots:
            f.mark(r, k, color, full=False, shape=shape)
            f.text(r, k, bold(name) + "  " + text, "right", dx=0.25, dy=0.05, color=color)


