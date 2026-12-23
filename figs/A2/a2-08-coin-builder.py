"""A2, Chapter 8, fig:cpl-coin-builder. The still picture of the moving figure: the comb with 0, 1, 3 and 6 neighbours."""

from _a2_08 import FULL, GREY, STRUT, comb, drawn, figure, listener, neighbour, page

HZ = 3.05 / 54                                     # centimetres for one hertz


@figure("a2-08-coin-builder", size=(FULL, 2.6), aspect="auto", kind="spectrum",
        alt="Four small spectra with 0, 1, 3 and 6 coins above them. The signal has one tall line, then two lines, then four, and then seven low ones, of "
            "which the outer two can hardly be seen. The axis is in hertz from the middle.")
def builder(c):
    page(c, FULL, 2.6)
    for k, n in enumerate((0, 1, 3, 6)):
        x0 = 0.15 + 3.38 * k
        c.segment((x0, 1.15), (x0 + 3.05, 1.15), color="ink", width=0.6)
        for t in (20, 0, -20):
            x = x0 + 1.525 - t * HZ
            c.tick((x, 1.15), (0, 1), length=5)
            c.label((x, 1.15), str(t).replace("-", "\u2212"), pos="below", size="footnotesize", gap=3.4, tick=True)
        drawn(c, lambda f, m=x0 + 1.525: m - f * HZ, 1.15, 3.3, comb(0, (7, n)), -27, 27, 1.0, 1.0)
        listener(c, x0 + 0.25, 5.95, 0.2)
        for i in range(n):
            neighbour(c, x0 + 0.72 + 0.41 * i, 5.95, i % 2 == 0, 0.18)
        c.text((x0 + 1.525, 5.3), STRUT + f"{n} neighbour" + ("" if n == 1 else "s"), color=GREY)
    c.text((6.73, 0.2), STRUT + "distance from the middle in hertz")
