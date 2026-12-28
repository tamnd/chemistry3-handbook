"""I3, Chapter 13: bars and curves. fig:mts-opening, fig:mts-first-minutes, fig:mts-check-first, fig:mts-mixture, fig:mts-gas, fig:mts-ring-chain,
fig:mts-check-far, fig:mts-problem-two, fig:mts-answer-two, fig:mts-door. The bars of the opening and the two points of fig:mts-first-minutes are the numbers of
data/I3/chauvin-peaks. The curves are computed from the equations of the chapter."""

import math

from _i3 import GIFT, METAL, OTHER, PHOSPHINE, SHORE, page, panel, say
from _i3_halves import HUE, bar, middle, rows, used
from chb.figlib import FULL, figure, tint

A, B, RING = HUE["A"], HUE["B"], HUE["ring"]


def frame(c, X, Y, x, y, xs=(), ys=(), xname="", yname="", fx="{:g}", fy="{:g}", end=0.25):
    c.arrow((X(x[0]), Y(y[0])), (X(x[1]) + end, Y(y[0])), color="ink", width=1.0)
    c.arrow((X(x[0]), Y(y[0])), (X(x[0]), Y(y[1]) + 0.25), color="ink", width=1.0)
    for v in xs:
        c.segment((X(v), Y(y[0])), (X(v), Y(y[0]) - 0.08), color="ink", width=0.9)
        say(c, X(v), Y(y[0]) - 0.32, fx(v) if callable(fx) else fx.format(v))
    for v in ys:
        c.segment((X(x[0]), Y(v)), (X(x[1]), Y(v)), color="light", width=0.6)
        say(c, X(x[0]) - 0.14, Y(v), fy.format(v), pos="left")
    if xname:
        say(c, X(x[1]) + end, Y(y[0]) - 0.78, xname, pos="left")
    if yname:
        say(c, X(x[0]) - 0.1, Y(y[1]) + 0.55, yname, pos="right")


def line(c, X, Y, f, a, b, hue, n=120, width=2.2, dash="solid"):
    c.path([(X(u), Y(f(u))) for u in (a + (b - a) * k / n for k in range(n + 1))], color=hue, width=width, dash=dash)


def dot(c, x, y, hue, r=0.11, fill=None):
    c.circle((x, y), r, fill=fill or hue, color=hue, width=1.6)


def one_ring():
    """The shares from the amounts, in percent."""
    names = ("lower", "middle", "upper")
    return {r["run"]: [100 * float(r[k]) / sum(float(r[j]) for j in names) for k in names] for r in rows() if r["rings"] == "1"}


@figure("i3-13-opening-three-peaks", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Three groups of three bars, the shares of chains with 9, 10 and 11 carbon atoms. After 7 minutes 25, 52 and 23 percent. After 14 minutes 24, 53 and 24 percent. After a "
            "day 24, 52 and 24 percent.")
def opening(c):
    page(c, FULL, 2.4)
    peaks = one_ring()
    for k, (run, title) in enumerate((("7 min", "after 7 minutes"), ("14 min", "after 14 minutes"), ("24 h", "after a day"))):
        x = 0.1 + 4.45 * k
        panel(c, x, 0.1, x + 4.36, 6.0, title)
        for j, (n, v, hue) in enumerate(zip((9, 10, 11), peaks[run], (A, RING, B), strict=True)):
            bar(c, x + 0.95 + 1.23 * j, 1.55, v * 0.058, 0.8, hue, rf"{v:.0f} \%")
            say(c, x + 0.95 + 1.23 * j, 1.22, str(n))
        c.segment((x + 0.35, 1.55), (x + 4.0, 1.55), color="ink", width=0.9)
        say(c, x + 2.18, 0.6, "carbon atoms", size="small", color="mutedtext")


@figure("i3-13-first-minutes-decide", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="The share of the middle chain against the changed share of the pentene from 0 to 50 percent. The path half by half is a level line at 50. The path pair by pair starts at 100 "
            "and falls to 50. Two points of Chauvin lie at 24 and 52, and at 54 and 53, near the level line.")
def first(c):
    page(c, FULL, 2.75)
    X, Y = lambda p: 1.5 + 0.187 * p, lambda s: 1.4 + 0.0455 * s
    frame(c, X, Y, (0, 57), (0, 100), (0, 10, 20, 30, 40, 50), (0, 25, 50, 75, 100), r"changed share of the pentene in \%", r"middle chain in \%")
    line(c, X, Y, lambda p: 100 * middle(p / 100), 0, 50, OTHER)
    line(c, X, Y, lambda p: 50, 0, 50, GIFT)
    say(c, X(14), Y(89), "pair by pair", pos="right", color=OTHER)
    say(c, X(4), Y(41), "half by half", pos="right", color=GIFT)
    every = {(r["run"], r["rings"]): r for r in rows()}
    for run, p, dx, dy in (("7 min", 24, 0.0, -0.45), ("14 min", 54, -0.35, -0.48)):
        r = every[(run, "0")]
        gone = 100 - float(r["middle_percent"])
        assert abs(gone - p) < 0.5
        v = float(every[(run, "1")]["middle_percent"])
        dot(c, X(gone), Y(v), METAL, 0.13)
        say(c, X(gone) + dx, Y(v) + dy, run.replace("min", "minutes"))
    say(c, X(57) + 0.3, Y(62.5), "Chauvin's runs", pos="left", color="mutedtext")


@figure("i3-13-check-what-comes-first", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Three sets of three bars for chains with 12, 14 and 16 carbon atoms. Set 1: 50, 0, 50. Set 2: 25, 50, 25. Set 3: 35, 30, 35.")
def check_first(c):
    page(c, FULL, 2.2)
    for k, shares in enumerate(((50, 0, 50), (25, 50, 25), (35, 30, 35))):
        x = 0.1 + 4.45 * k
        panel(c, x, 0.1, x + 4.36, 5.48, f"set {k + 1}")
        for j, (n, v, hue) in enumerate(zip((12, 14, 16), shares, (A, RING, B), strict=True)):
            bar(c, x + 0.95 + 1.23 * j, 1.55, v * 0.052, 0.8, hue, str(v))
            say(c, x + 0.95 + 1.23 * j, 1.22, str(n))
        c.segment((x + 0.35, 1.55), (x + 4.0, 1.55), color="ink", width=0.9)
        say(c, x + 2.18, 0.6, "carbon atoms", size="small", color="mutedtext")


def shares(f):
    return f * f, 2 * f * (1 - f), (1 - f) ** 2


@figure("i3-13-mixture-of-halves", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="Shares of three alkenes against the share f of the halves that are CH2. But-2-ene falls from 100 to 0. Ethene rises from 0 to 100. Propene is zero at both ends and has its "
            "top at one half with 50 percent.")
def mixture(c):
    page(c, FULL, 2.65)
    X, Y = lambda f: 1.5 + 10.6 * f, lambda s: 1.4 + 0.043 * s
    frame(c, X, Y, (0, 1), (0, 100), (0, 0.25, 0.5, 0.75, 1), (0, 25, 50, 75, 100), "share $f$ of the halves that are $\\mathrm{{=}CH_2}$", r"share of the alkenes in \%")
    for k, hue in ((0, METAL), (1, RING), (2, A)):
        line(c, X, Y, lambda f, k=k: 100 * shares(f)[k], 0, 1, hue)
    say(c, X(0.12) + 0.15, Y(82), "but-2-ene", pos="right", color=A)
    say(c, X(0.88) - 0.15, Y(82), "ethene", pos="left", color=METAL)
    say(c, X(0.5), Y(58), "propene, the mixed product", color=RING)
    dot(c, X(0.5), Y(50), RING)


@figure("i3-13-gas-leaves", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="The used part of the propene against ethene, on a ladder of factors of ten from 0.001 to 0.5. At 0.25 it is 50 percent, at 0.05 73 percent, at 0.005 90 percent and at 0.001 96 "
            "percent.")
def gas(c):
    page(c, FULL, 2.65)
    X, Y = lambda t: 1.5 + 3.75 * (t + 3), lambda s: 1.4 + 0.043 * s
    top = math.log10(0.5)
    frame(c, X, Y, (-3, top), (0, 100), (-3, -2, -1, math.log10(0.25)), (0, 25, 50, 75, 100), "ethene as a part of the first propene", r"used propene in \%, computed", fx=lambda t: f"{10**t:g}")
    line(c, X, Y, lambda t: 100 * used(10**t), -3, top, OTHER)
    for e, words, dx, dy in ((0.005, r"1/200: 90 \%", -0.1, -0.5), (0.25, r"closed flask: 50 \%", -0.25, -0.45)):
        assert abs(100 * used(e) - (90.5 if e < 0.1 else 50)) < 0.1
        dot(c, X(math.log10(e)), Y(100 * used(e)), GIFT)
        say(c, X(math.log10(e)) + dx, Y(100 * used(e)) + dy, words, pos="center" if e < 0.1 else "left", color=GIFT)


@figure("i3-13-ring-or-chain", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="The share of rings against the concentration in multiples of the effective molarity, from one hundredth to one hundred. It falls from 99 percent over 91 at one tenth, 50 at one and 9 at "
            "ten to 1 percent.")
def ring_chain(c):
    page(c, FULL, 2.6)
    X, Y = lambda t: 6.7 + 2.55 * t, lambda s: 1.4 + 0.0415 * s
    f = lambda t: 100 / (1 + 10**t)
    frame(c, X, Y, (-2, 2), (0, 100), (-2, -1, 0, 1, 2), (0, 25, 50, 75, 100), "concentration, in multiples of the effective molarity", r"share of rings in \%, computed", fx=lambda t: f"{10**t:g}")
    line(c, X, Y, f, -2, 2, RING)
    for t, words, dx, dy in ((-1, r"91 \%", 0.2, 0.32), (0, r"50 \%", 0.25, 0.2), (1, r"9 \%", 0.15, 0.35)):
        dot(c, X(t), Y(f(t)), RING)
        say(c, X(t) + dx, Y(f(t)) + dy, words, pos="right", color=RING)
    say(c, X(-1.9), Y(35), "the other end is nearer", pos="right", color="mutedtext")
    say(c, X(1.95), Y(66), "a neighbour is nearer", pos="left", color="mutedtext")


@figure("i3-13-check-how-far", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Three computed curves of the used part of the propene against time. Curve 1 passes 50 percent and goes on to 86. Curve 2 rises fast to 50 and stays there. Curve 3 rises four times more slowly and comes near 50 "
            "at the end.")
def how_far(c):
    page(c, FULL, 2.5)
    X, Y = lambda t: 1.5 + 1.72 * t, lambda s: 1.15 + 0.043 * s
    frame(c, X, Y, (0, 6), (0, 100), (), (0, 25, 50, 75, 100), "time", r"used part in \%")
    closed = lambda t: 50 * (1 - math.exp(-2 * t))                          # dx/dt = 1 - 2x: forward (1-x)^2, back x^2
    line(c, X, Y, lambda t: 100 * t / (1 + t), 0, 6, RING)                  # dx/dt = (1-x)^2: no ethene, no way back
    line(c, X, Y, closed, 0, 6, RING)
    line(c, X, Y, lambda t: closed(t / 4), 0, 6, RING)
    for x, y, n in ((3.6, 86, 1), (2.3, 42, 2), (2.3, 26, 3)):
        say(c, X(x), Y(y), rf"\textbf{{{n}}}", size="large", color=OTHER)


def two(c, X, Y):
    frame(c, X, Y, (0, 1), (0, 100), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 25, 50, 75, 100), "part of the halves that comes from P", r"share of the alkenes in \%")
    for k, hue in ((0, A), (1, RING), (2, B)):
        line(c, X, Y, lambda f, k=k: 100 * shares(f)[k], 0, 1, hue)


@figure("i3-13-problem-two-alkenes", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Three curves against the part of the halves that comes from P. Curve 1 falls from 100 to 0. Curve 2 is zero at both ends and has 50 in the middle. Curve 3 rises from 0 to 100.")
def problem(c):
    page(c, FULL, 2.55)
    X, Y = lambda f: 1.5 + 10.6 * f, lambda s: 1.4 + 0.041 * s
    two(c, X, Y)
    for f, y, n, hue in ((0.14, 85, 1, B), (0.5, 60, 2, RING), (0.86, 85, 3, A)):
        say(c, X(f), Y(y), rf"\textbf{{{n}}}", size="large", color=hue)


@figure("i3-13-answer-two-alkenes", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="The same three curves with their names Q, mixed and P. The curves of P and of the mixed product cross at two thirds with 44 percent. At 0.8 three filled points, 64, 32 and 4, lie on the curves. At 0.625 "
            "three open points, 45, 35 and 20, lie beside the curves, which say 39, 47 and 14.")
def answer(c):
    page(c, FULL, 2.95)
    X, Y = lambda f: 1.5 + 10.6 * f, lambda s: 1.4 + 0.05 * s
    two(c, X, Y)
    say(c, X(0.14), Y(86), "Q", size="large", color=B)
    say(c, X(0.44), Y(57), "mixed", color=RING, size="large")
    say(c, X(0.88), Y(88), "P", size="large", color=A)
    for f, sample, fill in ((0.8, (64, 32, 4), None), (0.625, (45, 35, 20), "white")):
        c.segment((X(f), Y(0)), (X(f), Y(74)), color=SHORE, width=1.0, dash="dashed")
        say(c, X(f), Y(74) + 0.28, "number 3" if f > 0.7 else "number 4", size="small", color="mutedtext", pos="center" if f > 0.7 else "left")
        for v, hue in zip(sample, (A, RING, B), strict=True):
            dot(c, X(f), Y(v), hue, 0.12, fill or tint(hue, 0.2))
    dot(c, X(2 / 3), Y(400 / 9), OTHER, 0.13, "white")
    say(c, X(0.712), Y(29), "number 2", size="small", color=OTHER)
    assert all(abs(100 * a - b) < 1e-9 for a, b in zip(shares(0.8), (64, 32, 4), strict=True))


HEIGHTS = ((19.88, 0.0), (23.0, 0.4), (24.0, 1.0))                  # kcal/mol, refs/jawiczuk2018.yaml


@figure("i3-13-better-neighbour-faster-wheel", size=(FULL, 2.15), aspect="auto", kind="graph",
        alt="The free energy to lose the phosphine for three ruthenium catalysts: 83.2 kJ/mol with two phosphines, 96.2 plus or minus 1.7 and 100.4 plus or minus 4.2 with one phosphine and one "
            "N-heterocyclic carbene.")
def heights(c):
    page(c, FULL, 2.15)
    X = lambda v: 5.6 + 0.262 * (v - 80)
    for v in (80, 85, 90, 95, 100, 105):
        c.segment((X(v), 1.25), (X(v), 5.15), color="light", width=0.8)
        say(c, X(v), 0.92, str(v))
    c.segment((X(80), 1.25), (X(107), 1.25), color="ink", width=1.0)
    say(c, X(107), 0.4, "height of the door in kJ/mol", pos="left")
    for k, ((v, e), words, hue) in enumerate(zip(HEIGHTS, ("two phosphines", "one phosphine, one carbene", "the same, another carbene"), (PHOSPHINE, GIFT, GIFT), strict=True)):
        y = 4.55 - 1.25 * k
        v, e = 4.184 * v, 4.184 * e
        assert abs(v - (83.2, 96.2, 100.4)[k]) < 0.05 and abs(e - (0, 1.7, 4.2)[k]) < 0.05
        say(c, 0.2, y, words, pos="right")
        c.segment((X(v - e), y), (X(v + e), y), color=hue, width=1.6)
        dot(c, X(v), y, hue, 0.14)
        say(c, X(v), y + 0.42, f"{v:.1f}", color=hue)
