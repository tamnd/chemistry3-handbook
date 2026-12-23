"""P4, Chapter 7, fig:hit-lab. The seven measured factors A with their uncertainties, and the factor of two balls for each pair."""

from _p4_07 import FULL, INK, MODEL, PAIRS, READY, SHAPE, bar, frame, label, math, page

from chb.figlib import figure

H = 3.1


@figure("p4-07-data-lab-air", size=(FULL, H), kind="graph",
        alt="Seven points with error bars for the measured factors A on a scale of powers of ten, between ten to the minus 13 and ten to the minus 11. A "
            "green line for two balls lies above all of them, between three and eleven times ten to the minus 10. The bar for O with hydrogen peroxide is "
            "far longer than the others.")
def data_lab_air(c):
    page(c, FULL, H)
    f = frame(c, (0, 7), (-14, -9), (1.7, 1.15, 12.9, 6.7))
    for v in range(-14, -8):
        c.segment(f(0, v), f(7, v), color="muted", width=0.35, dash="dotted")
        label(c, *f(0, v), f"$10^{{{v}}}$", "ink", "left", 5)
    c.segment(f(0, -14), f(7, -14), width=0.8)
    c.arrow(f(0, -14), (1.7, 7.1), width=0.8)
    label(c, 1.85, 7.25, r"$A$, cm$^3$/s", "ink")
    for i, p in enumerate(PAIRS):
        x, balls, a, u = i + 0.5, math.log10(math.sqrt(math.e) * p.all), math.log10(p.a), p.u / math.log(10)
        c.segment(f(x - 0.42, balls), f(x + 0.42, balls), color=MODEL, width=2.2)
        c.arrow(f(x - 0.24, balls), f(x - 0.24, a), color=SHAPE, width=0.9)
        c.segment(f(x, a - u), f(x, a + u), color=READY, width=1.3)
        for s in (-1, 1):
            c.segment(f(x - 0.07, a + s * u), f(x + 0.07, a + s * u), color=READY, width=1.3)
        c.point(f(x, a), color=READY, r=2.6)
        label(c, *f(x, -14), f"${p.tex}$", INK, "below", 6)
    label(c, *f(3.6, -9.25), r"two balls, $\sqrt{\mathrm{e}}\,\sigma\bar v_\mathrm{r}$", MODEL)
    label(c, *f(3.32, -10.75), r"$P$", SHAPE, "center", size="")
    label(c, *f(2.62, -12.6), "measured", READY)
