"""P9, Chapter 5: the pictures of the problems. All numbers are invented apart from the 1.25 of the iron counter."""

from _p9_05 import (
    FULL,
    GREY,
    INK,
    REACT,
    REF,
    UNKNOWN,
    Plot,
    W,
    bold,
    card,
    figure,
    lines,
    np,
    page,
    step,
    taken,
    words,
)


@figure("p9-05-problem-two-slopes", size=(FULL * 0.95, 2.7), aspect="auto", kind="graph",
        alt="Counts against the share of light taken for three dyes. The reference rises on a straight line to 880 at the share 0.088, dye X on a flatter one to 352, and dye Y starts steep and bends, with "
            "171, 322, 447 and 545.")
def two(c):
    wide = 0.95 * W
    c.view(0, wide, 0, 6.85)
    shares = [round(float(v), 4) for v in taken([0.01, 0.02, 0.03, 0.04])]
    assert shares == [0.0228, 0.045, 0.0667, 0.088]
    f = Plot(c, (1.35, 1.2, wide - 0.4, 6.05), (0, 0.1), (0, 1000))
    f.axes([0, 0.02, 0.04, 0.06, 0.08, 0.1], [0, 200, 400, 600, 800, 1000], "share of the light that is taken", "photons counted", fy="{:.0f}")
    y = [171, 322, 447, 545]
    f.curve([0, 0.095], [0, 950], REF)
    f.curve([0, 0.095], [0, 380], UNKNOWN)
    fit = np.polyfit([0, *shares], [0, *y], 3)
    x = np.linspace(0, 0.092, 100)
    f.curve(x, np.polyval(fit, x), REACT)
    for s, v in zip(shares, y, strict=True):
        f.mark(s, 10_000 * s, REF, full=False)
        f.mark(s, 4000 * s, UNKNOWN, full=False, shape="square")
        f.mark(s, v, REACT, full=False, shape="diamond")
        f.text(s, v, str(v), "right", dx=0.1, dy=-0.17 if v == 171 else -0.26, color=REACT, size="footnotesize", tick=True)
    f.text(shares[3], 880, "880", "left", dx=-0.15, dy=0.2, color=REF, size="footnotesize", tick=True)
    f.text(shares[3], 352, "352", "center", dy=-0.3, color=UNKNOWN, size="footnotesize", tick=True)
    f.text(0.052, 700, "the reference, yield 0.80", "left", color=REF)
    f.text(0.0995, 600, "dye Y", "left", dy=0.12, color=REACT)
    f.text(0.0995, 285, "dye X", "left", dy=0.0, color=UNKNOWN)


@figure("p9-05-problem-chain-of-references", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Four cards in a row, joined by arrows. The iron counter with 1.25, times 0.40 gives R with 0.50, times 1.40 gives X with 0.70, times 0.50 gives Y with 0.35. Below, apart from the row, a detector gives Y as 0.39.")
def hooks(c):
    page(c, 2.3)
    values = [1.25]
    for k in (0.40, 1.40, 0.50):
        values.append(values[-1] * k)
    assert [round(v, 2) for v in values] == [1.25, 0.50, 0.70, 0.35]
    wide = 2.3
    xs = [0.1 + wide / 2 + k * (W - 0.2 - wide) / 3 for k in range(4)]
    for k, (x, name, v, color) in enumerate(zip(xs, ("iron(II)", "R", "X", "Y"), values, (REF, UNKNOWN, UNKNOWN, UNKNOWN), strict=True)):
        card(c, x - wide / 2, 3.7, x + wide / 2, 5.4, color, 0.92)
        words(c, x, 4.95, bold(name), color=color)
        words(c, x, 4.3, f"yield {v:.2f}")
        if not k:
            words(c, x, 3.4, "at 254 nm", color=GREY)
        if k:
            step(c, (xs[k - 1] + wide / 2 + 0.08, 4.55), (x - wide / 2 - 0.08, 4.55), INK)
            words(c, (xs[k - 1] + x) / 2, 4.95, rf"$\times\,{('0.40', '1.40', '0.50')[k - 1]}$")
    x = xs[3]
    card(c, x - wide / 2, 0.5, x + wide / 2, 2.2, GREY, 0.92)
    words(c, x, 1.75, bold("Y"), color=INK)
    words(c, x, 1.1, "yield 0.39")
    card(c, 5.2, 0.7, 8.6, 2.0, INK, 0.94)
    lines(c, 6.9, 1.57, ["a detector,", "no reference"])
    step(c, (8.7, 1.35), (x - wide / 2 - 0.08, 1.35), INK)
    words(c, x, 2.95, "the same reaction", color=GREY)
    c.path([(x, 3.62), (x, 3.2)], color=GREY, width=0.9, dash="dashed")
    c.path([(x, 2.7), (x, 2.28)], color=GREY, width=0.9, dash="dashed")


@figure("p9-05-problem-chain-or-not", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Product in a second against photons in a second, both axes with equal steps for equal factors. Reaction A runs from 0.60 to 9.6 on a steep line, reaction B from 200 to 800 on a line that is half as steep.")
def chain(c):
    page(c, 2.8)
    photons = [1, 2, 4, 9, 16]
    a, b = [0.60, 1.2, 2.4, 5.4, 9.6], [200, 283, 400, 600, 800]
    assert all(abs(v / p - 0.6) < 1e-9 for v, p in zip(a, photons, strict=True)) and all(abs(v / p ** 0.5 / 200 - 1) < 0.002 for v, p in zip(b, photons, strict=True))
    f = Plot(c, (1.7, 1.2, W - 0.4, 6.25), (0.8, 20), (0.3, 1500), log=(True, True))
    f.axes([1, 2, 4, 9, 16], [1, 10, 100, 1000], "photons taken, in nmol in a second", "product, in nmol in a second", fy=lambda v: f"{v:g}")
    x = np.array([0.85, 19])
    f.curve(x, 0.6 * x, UNKNOWN)
    f.curve(x, 200 * x ** 0.5, REACT)
    for p, u, v in zip(photons, a, b, strict=True):
        f.mark(p, u, UNKNOWN, full=False, shape="square")
        f.mark(p, v, REACT, full=False)
        f.text(p, u, f"{u:.2f}" if u < 1 else f"{u:.1f}", "right", dx=0.15, dy=-0.25)
        f.text(p, v, str(v), "center", dy=0.33)
    f.text(3, 60, "reaction B", color=REACT)
    f.text(3, 6, "reaction A", color=UNKNOWN)
