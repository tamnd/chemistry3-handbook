"""P9, Chapter 6: lines of Stern and Volmer, computed ones and those of the open acetone data."""

from _p9_qch import (
    AVOGADRO,
    BACK,
    FULL,
    GLOW,
    GREY,
    INK,
    KSV,
    PALE,
    PART,
    WARM,
    Plot,
    acetone,
    bold,
    card,
    dot,
    figure,
    fit,
    np,
    page,
    ring,
    tint,
    words,
)

COLOURS = "real"
HELIUM = "helium, 10$^{18}$ atoms in 1 cm$^3$"
KNOWN = {302: (0.3458, 0.0814, 142), 305.5: (0.4219, 0.0983, 140), 308: (0.5641, 0.2268, 242), 310.5: (0.8107, 0.3093, 230), 320: (3.3502, 1.5635, 281), 325: (4.7385, 4.7330, 602)}


def bars(p, x, y, e, color=INK, r=0.09):
    """Measured points with their doubts."""
    for u, v, d in zip(x, y, e, strict=True):
        p.c.segment(p.at(u, max(v - d, p.ys[0])), p.at(u, min(v + d, p.ys[1])), color=color, width=0.9)
        dot(p.c, *p.at(u, v), color=color, r=r)


def line(nm):
    """The points of a colour and their best line, held against the numbers of the data folder and of the text."""
    x, y, e = acetone(nm)
    a, b, *_ = fit(x, y, e)
    k = b / a * 1e-18 * AVOGADRO / 1000
    assert abs(a - KNOWN[nm][0]) < 1e-4 and abs(b - KNOWN[nm][1]) < 1e-4 and abs(k - KNOWN[nm][2]) < 0.6
    return x, y, e, a, b


@figure("p9-06-glow-falls-line-rises", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two plots against the concentration of chloride from 0 to 50 millimoles in a litre. Left the glow that is left falls in a curve from 1 through 0.5 at 10 to 0.17 at 50. Right the old glow divided by the new one rises in a straight line from 1 through 2 at 10 to 6 at 50.")
def falls(c):
    """P9, Chapter 6, fig:qch-glow-falls. A model with 100 L/mol."""
    page(c, FULL, 2.8)
    q = np.array([0, 2, 5, 10, 20, 50.0])
    r = 1 + KSV * q / 1000
    for x0, ys, ticks, name, f in ((1.0, (0, 1.05), (0, 0.5, 1), "glow that is left, $F/F_0$", 1 / r), (8.1, (0, 6.4), (0, 1, 2, 3, 4, 5, 6), "$F_0/F$", r)):
        p = Plot(c, (x0, 1.25, x0 + 5.2, 5.9), (0, 52), ys)
        p.axes((0, 10, 20, 30, 40, 50), ticks, "chloride, mmol/L", name)
        left = x0 < 2
        p.curve(lambda u, s=left: (1 / (1 + KSV * u / 1000)) if s else 1 + KSV * u / 1000, color=GLOW if left else INK, width=1.6)
        p.level(0.5 if left else 2, 0, 10)
        p.upright(10, 0, 0.5 if left else 2)
        for u, v in zip(q, f, strict=True):
            ring(c, *p.at(u, v), color=GLOW if left else INK, r=0.12)
        if left:
            p.text(26, 0.62, "half is left at 10", pos="center")
        else:
            p.text(14, 1.75, "twice as high at 10", pos="right")
        p.text(28, 0.9 if left else 5.7, "model", color=GREY, pos="center")


@figure("p9-06-line-of-acetone", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Thirteen points with error bars for 302 nanometres against helium from 0 to 8.2 times ten to the eighteenth atoms in a cubic centimetre. They rise from 0.35 to 1.05, near a straight line with the height 0.346 at zero and the slope 0.0814. Two points lie clearly off the line.")
def one(c):
    """P9, Chapter 6, fig:qch-line-of-acetone."""
    page(c, FULL, 3.3)
    x, y, e, a, b = line(302)
    p = Plot(c, (1.2, 1.3, 13.0, 7.2), (0, 9), (0, 1.2))
    p.axes(range(10), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2), HELIUM, "how many times better 248 nm is", fy="{:.1f}")
    p.curve(lambda u: a + b * u, color=PART, width=1.5)
    bars(p, x, y, e, r=0.065)
    p.show("height at zero 0.346", (1.0, 0.13), 0.02, a - 0.015, pos="right")
    p.text(4.9, 0.33, "slope 0.0814", color=PART, pos="right")
    p.text(4.9, 0.23, "for each 10$^{18}$", color=PART, pos="right")
    p.text(0.4, 1.08, "302 nm, 13 measured points", pos="right")


@figure("p9-06-what-the-ends-mean", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A straight line that rises from the height a at zero. At the concentration one divided by the Stern-Volmer constant it has the height two a. Words name the left end, the molecule by itself, and the slope, the partner.")
def ends(c):
    """P9, Chapter 6, fig:qch-what-the-ends-mean. A sketch."""
    page(c, FULL, 2.7)
    p = Plot(c, (1.6, 1.2, 8.6, 6.1), (0, 2.1), (0, 3.3))
    p.axes((), (), "", "one divided by the yield")
    words(c, 8.6, 0.85, "partner, mol/L", pos="left")
    p.curve(lambda u: 1 + u, color=INK, width=1.8)
    p.level(2, 0, 1)
    p.upright(1, 0, 2)
    dot(c, *p.at(0, 1), color=GLOW)
    ring(c, *p.at(1, 2), color=PART)
    p.text(-0.07, 1, "$a$", pos="left")
    p.text(-0.07, 2, "$2a$", pos="left")
    words(c, p.at(1, 0)[0], 0.88, "$1/K_\\mathrm{SV}$")
    for y, hue, head, lines in ((5.2, GLOW, "left end", ("the molecule by itself,", "nobody disturbs it")), (3.45, PART, "slope$\\,/\\,a = K_\\mathrm{SV}$", ("the partner: how often,", "and for how long")), (1.7, INK, "twice the height", ("one half is lost",))):
        words(c, 9.2, y + 0.45, bold(head), pos="right", color=hue)
        for k, s in enumerate(lines):
            words(c, 9.2, y - 0.05 - 0.48 * k, s, pos="right")


@figure("p9-06-line-at-four-colours", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Points and lines for 302, 305.5, 308 and 310.5 nanometres against helium from 0 to 9. All rise. The lines start at 0.35, 0.42, 0.56 and 0.81. The two upper ones are clearly steeper. The first point of 308 nanometres lies far below its line.")
def four(c):
    """P9, Chapter 6, fig:qch-four-colours."""
    page(c, FULL, 3.4)
    p = Plot(c, (1.2, 1.3, 11.0, 7.4), (0, 9.2), (0, 3.7))
    p.axes(range(10), (0, 1, 2, 3), HELIUM, "how many times better 248 nm is")
    for nm, hue in ((302, "#1D4ED8"), (305.5, "#0F766E"), (308, WARM), (310.5, "#6D28D9")):
        x, y, e, a, b = line(nm)
        p.curve(lambda u, a=a, b=b: a + b * u, color=hue, width=1.2)
        bars(p, x, y, e, color=hue, r=0.08)
        v = a + b * 9.2
        words(c, 11.15, p.at(0, v)[1] + {302: -0.12, 305.5: 0.12}.get(nm, 0), f"{nm:g} nm", pos="right", color=hue)


@figure("p9-06-where-the-line-bends", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Two plots, 320 and 325 nanometres, with points and error bars and a grey best line. In both the points begin below the line, rise quickly above it and then flatten, so that the last ones are below the line again.")
def bends(c):
    """P9, Chapter 6, fig:qch-where-it-bends. Points beyond the frame do not exist; the bars are cut at the frame."""
    page(c, FULL, 3.0)
    for x0, nm, xs, ys, xt, yt in ((1.0, 320, (0, 7.6), (0, 15), (0, 2, 4, 6), (0, 5, 10, 15)), (8.1, 325, (0, 3.6), (0, 21), (0, 1, 2, 3), (0, 5, 10, 15, 20))):
        p = Plot(c, (x0, 1.3, x0 + 5.2, 6.3), xs, ys)
        x, y, e, a, b = line(nm)
        assert max(y) < ys[1]
        p.axes(xt, yt, HELIUM, "how many times better")
        p.curve(lambda u, a=a, b=b: a + b * u, b=min(xs[1], (ys[1] - a) / b), color=GREY, width=1.4, dash="dashed")
        bars(p, x, y, e, r=0.08)
        words(c, x0 + 0.3, 5.9, bold(f"{nm} nm"), pos="right")


@figure("p9-06-check-read-the-slope", size=(0.9 * FULL, 2.6), aspect="auto", kind="graph",
        alt="Five open rings on a straight line that begins at 1. At 4 millimoles in a litre the old glow divided by the new one is 2, at 8 it is 3.")
def slope(c):
    """P9, Chapter 6, fig:qch-check-slope. Invented points with 250 L/mol."""
    page(c, 0.9 * FULL, 2.6)
    p = Plot(c, (1.3, 1.25, 10.8, 5.6), (0, 10), (0, 4))
    p.axes(range(0, 11, 2), range(5), "partner, mmol/L", "$F_0/F$")
    for v in (1, 2, 3, 4):
        p.level(v, color=PALE, width=0.6, dash="solid")
    for u in (2, 4, 6, 8, 10):
        p.upright(u, color=PALE, width=0.6, dash="solid")
    p.curve(lambda u: 1 + 0.25 * u, color=INK, width=1.4)
    for u in (0, 2, 4, 6, 8):
        ring(c, *p.at(u, 1 + 0.25 * u), color=PART)
