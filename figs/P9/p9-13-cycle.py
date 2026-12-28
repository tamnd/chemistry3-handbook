"""Figures of P9 Chapter 13, Section 4: the ruthenium ion in its round, the heights of the stations, and the wrong idea and the two problems about it.

The potentials of the ion are those of bock1979, in volts: 2.10 between the excited ion and the ion at rest. The partners A (-0.60 V) and D (+0.90 V) are invented.
"""

from _p9_lgt import (
    BAD,
    CAT,
    DONE,
    FARADAY,
    FINE,
    FULL,
    GIVER,
    GLOW,
    GREY,
    HEAT,
    INK,
    TAKER,
    Plot,
    bold,
    card,
    disc,
    figure,
    hue,
    np,
    page,
    star,
    wavy,
    words,
)

A, D, UP, DOWN = -0.60, 0.90, (-0.81, 1.29), 2.10
HEIGHTS = (0.0, DOWN, DOWN - (A - UP[0]), DOWN - (A - UP[0]) - (UP[1] - D))
assert [round(h, 2) for h in HEIGHTS] == [0, 2.10, 1.89, 1.50]
assert round(HEIGHTS[3], 2) == round(D - A, 2)
assert [round(h * FARADAY) for h in HEIGHTS] == [0, 203, 182, 145]
BLUE452 = hue(452)


def ion(c, x, y, text, excited=False, color=CAT):
    disc(c, x, y, 0.55, color, text, k=0.55, size="small", width=1.3)
    if excited:
        star(c, x + 0.5, y + 0.6, 0.26)


def bend(c, p, q, r, color):
    """A curved arrow from p to r that leans towards q."""
    t = np.linspace(0, 1, 25)
    pts = [tuple((1 - u) ** 2 * np.array(p) + 2 * u * (1 - u) * np.array(q) + u * u * np.array(r)) for u in t]
    c.path(pts[:-1], color=color, width=1.4)
    c.arrow(pts[-3], pts[-1], color=color, width=1.4)


@figure("p9-13-round-with-a-photon", size=(FULL, 3.15), aspect="auto", kind="mechanism",
        alt="A cycle with three stations. At the top station 1, the ion Ru two plus. A blue straight arrow for the photon leads to station 2 at the lower right, the excited ion with a star. From there an arrow leads to station 3 at the lower left, Ru three plus. Beside it A comes in and A minus goes out. From station 3 an arrow leads back to station 1. Beside it D comes in and D plus goes out.")
def cycle(c):
    """P9, Chapter 13, fig:lgt-round, the still picture: all three stations at once."""
    page(c, FULL, 3.15)
    top, right, left = (6.73, 6.1), (9.9, 1.75), (3.56, 1.75)
    ion(c, *top, "Ru$^{2+}$")
    ion(c, *right, "Ru$^{2+}$*", excited=True)
    ion(c, *left, "Ru$^{3+}$")
    words(c, top[0], 7.1, bold("1") + "  at rest")
    words(c, right[0] + 1.0, 1.75, bold("2") + "  excited", pos="right")
    words(c, right[0] + 1.0, 1.2, "2.10 V up", pos="right")
    words(c, left[0] - 0.85, 1.75, bold("3") + "  a strong taker", pos="left")
    c.arrow((7.25, 5.45), (9.3, 2.6), color=BLUE452, width=2.4)
    words(c, 8.75, 4.35, "a blue photon", pos="right", color=BLUE452)
    c.arrow((8.95, 1.75), (4.3, 1.75), color=INK, width=1.6)
    bend(c, (8.2, 0.55), (6.75, 2.75), (5.3, 0.55), TAKER)
    words(c, 8.35, 0.45, "A", pos="right", color=TAKER)
    words(c, 5.15, 0.45, "A$^-$", pos="left", color=TAKER)
    words(c, 6.73, 2.15, "0.21 V down")
    c.arrow((4.1, 2.5), (6.2, 5.45), color=INK, width=1.6)
    bend(c, (3.15, 3.1), (6.2, 3.7), (3.95, 5.35), GIVER)
    words(c, 3.0, 3.1, "D", pos="left", color=GIVER)
    words(c, 3.8, 5.5, "D$^+$", pos="left", color=GIVER)
    words(c, 5.6, 3.95, "0.39 V down", pos="right")


def stairs(c, f, hs, labels, color, down, wrong=None):
    """Four heights from left to right with the photon and the jumps between them. down: the words at the steps down."""
    half = 0.36
    for k, (h, s) in enumerate(zip(hs, labels, strict=True)):
        a, b = f.at(k - half, h), f.at(k + half, h)
        c.segment(a, b, color=color[k], width=3.0, dash="dashed" if k == wrong else None)
        if s:
            words(c, *f.at(k, h - 0.17), s)
    c.arrow(f.at(0.55, hs[0]), f.at(0.55, hs[1]), color=BLUE452, width=2.4)
    c.segment(f.at(0.36, hs[0]), f.at(0.65, hs[0]), color=GREY, width=0.8, dash="dashed")
    c.segment(f.at(0.45, hs[1]), f.at(0.65, hs[1]), color=GREY, width=0.8, dash="dashed")
    for k in (1, 2):
        wavy(c, f.at(k + 0.5, hs[k]), f.at(k + 0.5, hs[k + 1]), turns=2, color=HEAT)
        c.segment(f.at(k + half, hs[k]), f.at(k + 0.62, hs[k]), color=GREY, width=0.8, dash="dashed")
        if down:
            words(c, *f.at(k + 0.5, hs[k] + 0.14), down[k - 1], color=HEAT)


@figure("p9-13-energies-around-the-cycle", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Four levels from left to right with an axis in volts for one electron. Station 1 at 0. A blue arrow up to station 2 at 2.10. A short wavy arrow down by 0.21 to station 3 at 1.89. A wavy arrow down by 0.39 to station 1 again at 1.50. At the right a bracket from 0 to 1.50 for what stays.")
def energies(c):
    """P9, Chapter 13, fig:lgt-energies."""
    page(c, FULL, 2.9)
    f = Plot(c, (1.5, 0.6, 12.0, 6.6), (-0.6, 3.6), (-0.4, 2.5))
    f.axes(yticks=(0, 0.5, 1, 1.5, 2), ylabel="V for one electron")
    stairs(c, f, HEIGHTS, ("Ru$^{2+}$, A, D", "Ru$^{2+}$*, A, D", "Ru$^{3+}$, A$^-$, D", "Ru$^{2+}$, A$^-$, D$^+$"), (INK, GLOW, CAT, DONE), ("0.21 V", "0.39 V"))
    words(c, *f.at(0.62, 1.0), "the photon lends 2.10 V", pos="right", color=BLUE452)
    c.segment(f.at(-0.3, 0), f.at(3.6, 0), color=GREY, width=0.7, dash="dotted")
    c.arrow(f.at(3.5, 0), f.at(3.5, 1.5), color=DONE, width=1.5)
    words(c, *f.at(3.42, 0.75), "1.50 V stay", pos="left", color=DONE)
    for k, s in enumerate(("station 1", "station 2", "station 3", "1 again")):
        words(c, *f.at(k, HEIGHTS[k] + (0.14 if k != 1 else 0.15)), bold(s), size=FINE)


@figure("p9-13-with-and-without-light", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Two pictures with the same height scale. Left, without light: a level at 0 and a level at 1.50 volts, and a grey arrow up between them that is crossed out. Right, with the catalyst and a photon: up by 2.10 volts on a blue arrow, then two steps down to 1.50 volts.")
def ways(c):
    """P9, Chapter 13, fig:lgt-with-without."""
    page(c, FULL, 2.6)
    for x0, x1, s in ((0.05, 5.1, "without light"), (5.3, 13.41, "with the catalyst and a photon")):
        card(c, x0, 0.1, x1, 6.5)
        words(c, (x0 + x1) / 2, 6.1, bold(s))
    y = lambda v: 1.3 + 1.95 * v
    for x, h, s in ((1.3, 0, "A, D"), (3.9, 1.5, "A$^-$, D$^+$")):
        c.segment((x - 0.75, y(h)), (x + 0.75, y(h)), color=INK if h == 0 else DONE, width=3.0)
        words(c, x, y(h) - 0.42, s)
    c.arrow((2.6, y(0)), (2.6, y(1.5)), color=GREY, width=1.8)
    c.segment((2.35, y(0.62)), (2.85, y(0.88)), color=BAD, width=2.0)
    c.segment((2.35, y(0.88)), (2.85, y(0.62)), color=BAD, width=2.0)
    words(c, 2.4, y(1.2), "1.50 V", pos="left")
    f = Plot(c, (5.4, y(0) - 0.4 * 1.95, 13.3, y(2.5)), (-0.55, 3.5), (-0.4, 2.5))
    stairs(c, f, HEIGHTS, ("A, D", "", "", "A$^-$, D$^+$"), (INK, GLOW, CAT, DONE), None)
    words(c, *f.at(0.5, 1.2), "2.10 V", pos="left", color=BLUE452)
    words(c, *f.at(1.3, 1.25), "two steps down", pos="right", color=HEAT)


def plain(c, hs, xs, colors, labels):
    """A height map with an axis in volts and no arrows."""
    f = Plot(c, (1.5, 0.7, 13.0, 6.0), (0, 4), (0, 2.8))
    f.axes(yticks=(0, 0.5, 1, 1.5, 2, 2.5), ylabel="V for one electron")
    for x, h, k, s in zip(xs, hs, colors, labels, strict=True):
        c.segment(f.at(x - 0.33, h), f.at(x + 0.33, h), color=k, width=3.0)
        words(c, *f.at(x, h + 0.16), s)
    return f


@figure("p9-13-check-where-it-pays", size=(FULL, 2.7), aspect="auto", kind="energy-profile",
        alt="Four levels from left to right with an axis in volts for one electron: station 1 at 0, station 2 at 2.40, station 3 at 2.05, and station 1 again at 1.30. No arrows.")
def pays(c):
    """P9, Chapter 13, fig:lgt-check-pays. Invented."""
    page(c, FULL, 2.7)
    plain(c, (0, 2.40, 2.05, 1.30), (0.5, 1.5, 2.5, 3.5), (INK, GLOW, CAT, DONE), (bold("1") + "   0", bold("2") + "   2.40", bold("3") + "   2.05", bold("1 again") + "   1.30"))


@figure("p9-13-problem-which-station", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Four levels with letters and an axis in volts for one electron, in no order: P at 2.30, Q at 0, R at 1.40, S at 2.60.")
def stations(c):
    """P9, Chapter 13, fig:lgt-problem-station. Invented."""
    page(c, FULL, 2.6)
    plain(c, (2.30, 0, 1.40, 2.60), (0.5, 1.5, 2.5, 3.5), (INK,) * 4, (bold("P") + "   2.30", bold("Q") + "   0", bold("R") + "   1.40", bold("S") + "   2.60"))


@figure("p9-13-problem-broken-cycle", size=(FULL, 2.7), aspect="auto", kind="energy-profile",
        alt="Four levels from left to right with an axis in volts for one electron, as a student has drawn them: station 1 at 0, station 2 at 2.10, station 3 at 1.70, station 1 again at 1.50.")
def broken(c):
    """P9, Chapter 13, fig:lgt-problem-broken. Invented; the last height is the fault."""
    page(c, FULL, 2.7)
    plain(c, (0, 2.10, 1.70, 1.50), (0.5, 1.5, 2.5, 3.5), (INK, GLOW, CAT, DONE), (bold("1") + "   0", bold("2") + "   2.10", bold("3") + "   1.70", bold("1 again") + "   1.50"))


@figure("p9-13-error-catalyst-gets-used", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Two fields. Before: ten blue arrows for photons, one orange ion in the middle, ten discs D and ten discs A. After ten rounds: no photons, the same orange ion, ten discs D plus and ten discs A minus.")
def used(c):
    """P9, Chapter 13, fig:lgt-error-catalyst."""
    page(c, FULL, 2.6)
    for x, s, lit in ((0.05, "before", True), (6.83, "after ten rounds", False)):
        card(c, x, 0.1, x + 6.58, 6.5)
        words(c, x + 3.29, 6.05, bold(s))
        for k in range(10):
            u, v = x + 0.62 + 0.62 * (k % 2), 1.35 + 0.8 * (k // 2)
            disc(c, u, v, 0.27, GIVER, "D" if lit else "D$^+$", k=0.75 if lit else 0.45)
            disc(c, x + 6.58 - 0.62 - 0.62 * (k % 2), v, 0.27, TAKER, "A" if lit else "A$^-$", k=0.75 if lit else 0.45)
            if lit:
                c.arrow((x + 2.05 + 0.275 * k, 5.6), (x + 2.05 + 0.275 * k, 4.75), color=BLUE452, width=1.3)
        ion(c, x + 3.29, 3.0, "Ru$^{2+}$")
        words(c, x + 3.29, 4.35 if lit else 5.2, "ten photons" if lit else "no photon left", color=BLUE452 if lit else GREY)
        words(c, x + 3.29, 1.95, "one ion" if lit else "the same ion", color=CAT)
        words(c, x + 3.29, 0.55, "ten D and ten A" if lit else "ten D$^+$ and ten A$^-$")


