"""E4, Chapter 9, Section 9.3: the ladder of lives, life against size, a grain that shrinks, one granite after three times, and the check on three grains."""

import math

# names
from _e4_wea import BIO, CALC, FULL, GREY, KFS, MUSC, OLIV, PLAG, QUARTZ, W, BACK, FILL, grain, life, left, line, page, plot, powers, rect, says, tint, words, curve, figure
# end

LADDER = [("calcite", "calcite", CALC), ("anorthite", "anorthite", "#1E5B8A"), ("forsterite", "olivine", OLIV), ("labradorite", "labradorite", "#3F7CAD"), ("andesine", "andesine", PLAG),
          ("oligoclase", "oligoclase", "#7BA6CB"), ("biotite", "biotite", BIO), ("K-feldspar", "K-feldspar", KFS), ("albite", "albite", "#9DBEDA"), ("muscovite", "muscovite", MUSC)]


@figure("e4-09-ladder-of-lives", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Bars on a scale with powers of ten from 0.1 to 100 million years. Calcite lasts two months, anorthite 200 years, olivine 1000, andesine 34,000, biotite, K-feldspar and albite some hundred thousand, muscovite 3 million and quartz 15 to 68 million years.")
def ladder(c):
    page(c, FULL, 3.3)
    x0, x1, y0, y1 = 2.5, W - 0.5, 1.25, 8.1
    names = [(0, "1"), (2, "100"), (4, "10,000"), (6, "1 million"), (8, "100 million")]

    def px(t):
        return x0 + (x1 - x0) * (math.log10(t) + 1.2) / 9.4

    for p in range(-1, 9):
        c.segment((px(10**p), y0), (px(10**p), y1), color="light", width=0.7, layer=BACK)
    for p, t in names:
        words(c, px(10**p), y0 - 0.32, t)
    rows = [*LADDER, ("quartz", "quartz", QUARTZ)]
    d = (y1 - y0) / len(rows)
    for k, (m, name, colour) in enumerate(rows):
        y = y1 - d * (k + 0.5)
        words(c, x0 - 0.1, y, name, pos="left")
        a = life("quartz-fast") if m == "quartz" else life(m)
        rect(c, x0, y - 0.2, px(a), y + 0.2, colour=colour, width=1.0, fill=tint(colour, 0.5), layer=FILL)
        if m == "quartz":
            rect(c, px(a), y - 0.2, px(life("quartz-slow")), y + 0.2, colour=colour, width=1.0, fill=tint(colour, 0.85), layer=FILL, dash="dashed")
    c.path([(x0, y1), (x0, y0), (x1 + 0.2, y0)], width=1.0)
    words(c, x0, y0 - 0.85, "years, for a grain of 1 mm", pos="right", colour="mutedtext")
    says(c, W - 0.2, y0 - 0.85, "computed from measured rates")


@figure("e4-09-half-the-size-half-the-life", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Life in years against the diameter of a grain from 0.001 to 10 mm, both on scales with powers of ten. Three parallel lines rise: calcite lowest, andesine in the middle, quartz highest.")
def half(c):
    page(c, FULL, 2.7)
    at = powers(c, (2.4, 1.2, 10.8, 5.9), (1e-3, 10), (1e-4, 1e9), ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10")),
                ((-3, "0.001"), (0, "1"), (3, "1000"), (6, "1 million"), (9, "1 billion")), "diameter in mm", "life in years", minor=False)
    for m, name, colour in (("calcite", "calcite", CALC), ("andesine", "andesine", PLAG), ("quartz-fast", "quartz", GREY)):
        line(c, at, [(1e-3, life(m, 1e-6)), (10, life(m, 1e-2))], colour=colour, width=2.2)
        words(c, 10.95, at(10, life(m, 1e-2))[1], name, pos="right")
    says(c, W - 0.2, 0.4, "computed")


def shrink(c, box, names):
    at = plot(c, box, (0, 500), (0, 1), (0, 100, 200, 300, 400, 500), (0, 0.5, 1), "thousand years", "diameter in mm", ytick=lambda v: f"{v:g}")
    for m, name, colour, x, y in names:
        t = life(m) / 1000
        curve(c, at, lambda u: max(0.0, 1 - u / t), 0, min(500, t), colour=colour, width=2.2, n=2)
        words(c, *at(x, y), name, pos="right")
    return at


@figure("e4-09-a-grain-gets-smaller", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The diameter of three grains against time up to 500,000 years. Andesine falls to zero after 34,000 years, albite in a straight line after 340,000 years, muscovite has lost less than a fifth at the end.")
def shrinks(c):
    page(c, FULL, 2.7)
    shrink(c, (1.4, 1.3, W - 1.0, 5.7), (("andesine", "andesine", PLAG, 38, 0.12), ("albite", "albite", "#1E5B8A", 210, 0.47), ("muscovite", "muscovite", "#7A7A52", 330, 0.98)))
    says(c, W - 0.2, 0.35, "computed for the beaker")


SHOWN = [("andesine", "andesine", PLAG), ("biotite", "biotite", BIO), ("K-feldspar", "K-feldspar", KFS), ("albite", "albite", "#1E5B8A"), ("muscovite", "muscovite", MUSC), ("quartz-fast", "quartz", QUARTZ)]


@figure("e4-09-granite-over-time", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Bars of six minerals at three times. After a season all six are whole. After 10,000 years 35 percent of the andesine is left, and most of the other ones. After a million years only quartz and about a quarter of the muscovite are left.")
def granite(c):
    page(c, FULL, 2.7)
    for k, (t, name) in enumerate(((0.25, "a season"), (1e4, "10,000 years"), (1e6, "a million years"))):
        x0 = 1.5 + 4.05 * k
        at = plot(c, (x0, 2.2, x0 + 3.5, 5.6), (0, 6), (0, 100), (), (0, 50, 100) if k == 0 else (), "", r"\% left" if k == 0 else "")
        for j, (m, word, colour) in enumerate(SHOWN):
            v = 100 * left(m, t)
            (u0, z0), (u1, z1) = at(j + 0.15, 0), at(j + 0.85, v)
            if v > 0:
                rect(c, u0, z0, u1, z1, colour=colour, width=1.0, fill=tint(colour, 0.5), layer=FILL)
            words(c, (u0 + u1) / 2, 1.88, ("Ad", "Bi", "Kf", "Ab", "Mu", "Qz")[j])
        words(c, x0 + 1.75, 6.35, r"\textbf{" + name + "}")
    words(c, 0.4, 1.05, "Ad andesine, Bi biotite, Kf K-feldspar, Ab albite, Mu muscovite, Qz quartz", pos="right", colour="mutedtext")
    says(c, W - 0.2, 0.4, "computed for the beaker, grains of 1 mm")


assert round(left("andesine", 1e4), 2) == 0.35 and round(left("muscovite", 1e6), 2) == 0.27 and left("albite", 1e6) == 0


@figure("e4-09-check-which-goes-next", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Three grains. A is 2 mm across with a logarithm of the rate of minus 11. B is 0.5 mm with minus 12. C is 0.3 mm with minus 11.5.")
def check(c):
    page(c, FULL, 1.9)
    for x, name, d, k, colour, r in ((2.2, "A", "2 mm", "-11", PLAG, 1.0), (6.7, "B", "0.5 mm", "-12", KFS, 0.45), (11.2, "C", "0.3 mm", "-11.5", CALC, 0.32)):
        grain(c, x, 3.4, r, colour)
        words(c, x, 3.4, r"\textbf{" + name + "}", gap=0)
        words(c, x, 1.85, d)
        words(c, x, 1.15, r"$\log k_\mathrm{r} = " + k + "$")
    says(c, W - 0.2, 0.4, "invented")
