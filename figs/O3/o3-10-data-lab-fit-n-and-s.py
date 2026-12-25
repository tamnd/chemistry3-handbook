"""O3, Chapter 10, fig:may-lab-fit. The line through five points and the two that were kept back."""

from _o3_10 import IN, OUT, dots, fit, page, plot, points, spot, words

from chb.figlib import FULL, figure

H = 3.3
ROW = sorted(points("DMAP"), reverse=True)
S, ERR, Y0, _ = fit(ROW[1:-1])


@figure("o3-10-data-lab-fit-n-and-s", size=(FULL, H), kind="graph",
        alt="The five points with a line of slope 0.63 through them. The line goes on to both sides and passes close to two open rings, the measured values 7.14 for cation 1 and "
            "3.36 for cation 7.")
def answer(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.25, 12.4, 7.35), (-11, -3), (3, 8), range(-11, -2), range(3, 9))
    f.curve(lambda e: S * e + Y0, ROW[1][0], ROW[-2][0], color=IN, width=1.5)
    f.curve(lambda e: S * e + Y0, -10.6, ROW[-2][0], color=IN, width=1.1, dash="dashed")
    f.curve(lambda e: S * e + Y0, ROW[1][0], -3, color=IN, width=1.1, dash="dashed")
    dots(c, f, ROW[1:-1], r=0.09)
    for e, y in (ROW[0], ROW[-1]):
        p = spot(f, e, y)
        c.circle(p, 0.12, fill="white", color=OUT, width=1.4)
        words(c, p[0] + 0.3, p[1] - 0.25, f"foretold ${S * e + Y0:.2f}$, measured ${y:.2f}$", OUT, "right" if e < -8 else "left") if e < -8 else \
            words(c, p[0] - 0.1, p[1] - 1.55, f"foretold ${S * e + Y0:.2f}$, measured ${y:.2f}$", OUT)
    words(c, 1.5, 6.8, f"$s_\\mathrm{{N}} = {S:.2f} \\pm {ERR:.2f}$ (5 points)", IN, "right")
    words(c, 1.5, 6.25, f"$N = {Y0 / S:.1f}$", IN, "right")
