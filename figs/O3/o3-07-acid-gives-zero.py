"""O3, Chapter 7, fig:ham-acid-zero. One family of esters with hydroxide and with acid."""

from _o3_07 import (
    FULL, HEIGHT_NINE, IN_ACID_100, NINE, OUT, PULL, RATE_NAME, RHO_NINE, SIGMA_NAME, dot, figure, fit, graph, line, page,
    relative, say,
)

FLAT = relative(IN_ACID_100)
B, _, A, _ = fit([(s, v) for *_, s, v in FLAT])


@figure("o3-07-acid-gives-zero", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Two sets of esters against sigma. With hydroxide nine full points rise steeply along a line with the slope 2.48. With acid five "
            "square points from para CH3 to meta NO2 stay on a flat line at zero.")
def acid_gives_zero(c):
    page(c, FULL, 2.95)
    f = graph(c, (1.3, 1.1, 10.2, 6.7), (-0.4, 0.9), (-1, 2.2), SIGMA_NAME, RATE_NAME, [-0.4, 0, 0.4, 0.8], [-1, 0, 1, 2], yd=0)
    line(c, f, RHO_NINE, HEIGHT_NINE, -0.36, 0.84, PULL, 1.4)
    line(c, f, B, A, -0.36, 0.86, OUT, 1.4)
    for x, y in NINE:
        dot(c, f, x, y, colour=PULL)
    for *_, x, y in FLAT:
        dot(c, f, x, y, colour=OUT, square=True)
    p = f(0.9, 1.9)
    say(c, p[0] + 0.15, p[1], "with hydroxide", PULL, "right")
    say(c, p[0] + 0.15, p[1] - 0.45, r"$\rho = 2.48$", PULL, "right")
    p = f(0.9, 0)
    say(c, p[0] + 0.15, p[1] + 0.2, "with acid", OUT, "right")
    say(c, p[0] + 0.15, p[1] - 0.25, r"$\rho = 0.00$", OUT, "right")
