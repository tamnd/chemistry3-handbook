"""M1, Chapter 12, fig:rop-problem-line. Five invented points: the logarithm of the ring that is left against 1000/T."""

from _m1_12 import FULL, INVENTED, ONE, W, dot, figure, graph, page


@figure("m1-12-problem-line-of-a-ring", size=(FULL, 2.3), kind="graph",
        alt="Five points on squared paper, without a line. From the left: 2.54 and minus 0.12, 2.68 and minus 0.48, 2.83 and minus 0.87, 3.00 and minus 1.31, 3.19 and minus 1.83.")
def f(c):
    page(c, FULL, 2.3)
    g = graph(c, (2.4, 3.3), (-2, 0.5), (1.4, 1.15, W - 0.5, 5.1), [round(2.4 + 0.1 * k, 1) for k in range(10)], [-2, -1.5, -1, -0.5, 0, 0.5],
              "$1000/T$ (T in kelvin)", r"$\ln\,[\mathrm{M}]_\mathrm{eq}$ (mol/L)")
    for p in INVENTED:
        dot(c, g(*p), "full", ONE, 0.1)
