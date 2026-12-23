"""P3, Chapter 11, fig:osm-two-mu. The potentials of pure water and of a brine that freezes at -5 degrees, counted from ice."""

from _p3_11 import BRINE, ICE, R, T0, WATER, arrowhead, curve, dot, draw, gap, graph, lna, page, tint, words

from chb.figlib import WIDE, figure


@figure("p3-11-mu-of-ice-and-brine", size=(WIDE, 3.1), aspect="auto", kind="graph",
        alt="Chemical potential of water minus that of ice against temperature from minus 8 to 4 degrees. The line of ice is the zero line. The line of pure water falls and cuts it at 0 degrees. The line of salt water lies 108 joules per mole lower and cuts it at minus 5 degrees. "
            "Between minus 5 and 0 degrees ice is higher than salt water.")
def two(c):
    page(c, WIDE, 3.1)
    f = graph(c, (-8, 4), (-200, 200), (1.6, 1.25, 10.3, 6.9), [-8, -6, -4, -2, 0, 2, 4], [-200, -100, 0, 100, 200], "temperature in °C", r"$\mu - \mu_\mathrm{ice}$ in J/mol", left=1.4)
    ln = lna(5)
    def pure(t):
        return gap(T0 + t)
    def brine(t):
        return gap(T0 + t) + R * (T0 + t) * ln
    assert abs(brine(-5)) < 1.5 and round(-R * (T0 - 5) * ln) == 108
    low = curve(brine, -5, 0)
    c.path([tuple(f(-5, 0)), tuple(f(0, 0)), *[tuple(f(*p)) for p in low[::-1]]], closed=True, fill=tint(ICE, 0.8), color=None)
    draw(c, f, [(-8, 0), (4, 0)], ICE, 2.4)
    draw(c, f, curve(pure, -8, 4), WATER, 2.0)
    draw(c, f, curve(brine, -8, 3.9), BRINE, 2.0)
    arrowhead(c, tuple(f(-3, pure(-3) - 6)), tuple(f(-3, brine(-3) + 4)), "ink", 1.0)
    words(c, *f(-3.25, 22), "108", pos="left", size="footnotesize")
    dot(c, f(0, 0), WATER, 0.09)
    dot(c, f(-5, 0), BRINE, 0.09)
    words(c, *f(-6.3, 172), "pure water", WATER, pos="right")
    words(c, *f(0.9, -160), "salt water", BRINE, pos="left")
    words(c, *f(3.9, 24), "ice", ICE, pos="left")
    words(c, *f(-1.15, -24), "ice melts", ICE, size="footnotesize")
