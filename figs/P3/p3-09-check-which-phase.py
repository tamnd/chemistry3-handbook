"""P3, Chapter 9, fig:ice-check-lines. The potentials of three phases of an invented substance at 1 bar."""

from _p3_09 import ICE, STEAM, WATER, draw, graph, page, words

from chb.figlib import WIDE, figure


@figure("p3-09-check-which-phase", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="Three falling lines from 150 to 450 kelvin. A is the least steep, B is steeper, C is steepest. A and B cross at 250 kelvin, B and C at 350 kelvin.")
def lines(c):
    page(c, WIDE, 2.7)
    f = graph(c, (150, 450), (-18, 8), (1.2, 1.15, 10.0, 6.15), (150, 200, 250, 300, 350, 400, 450), (-15, -10, -5, 0, 5), "temperature in K", r"$\mu$ \strut in kJ/mol", left=1.05)

    def a(T): return -0.03 * (T - 250)
    def b(T): return -0.06 * (T - 250)
    def d(T): return b(350) - 0.11 * (T - 350)
    assert a(250) == b(250) and b(350) == d(350) and abs(a(325) - d(325)) > 0.5
    for g, x0, x1, col, dash in ((a, 150, 450, ICE, "solid"), (b, 150, 450, WATER, "dashed"), (d, 223, 450, STEAM, "dash dot")):
        draw(c, f, [(x0, g(x0)), (x1, g(x1))], col, 2.0, dash)
    words(c, *f(440, a(440) + 1.5), "A", ICE)
    words(c, *f(440, b(440) + 1.5), "B", WATER)
    words(c, *f(240, d(240) + 0.6), "C", STEAM, pos="right")
