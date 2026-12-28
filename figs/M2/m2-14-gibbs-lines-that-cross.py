"""M2, Chapter 14, fig:flp-gibbs. Two forms of one solid: their Gibbs energies against the temperature, and the difference for zirconia in numbers (robie1995)."""

from _m2_14 import COLD, FULL, HOT, figure, page, pl, say

HEAT, TURN = 8.08, 1478                                                  # kJ/mol and K: monoclinic to tetragonal zirconia


def ahead(t):
    """The Gibbs energy of the hot form above that of the cold one, with a constant heat and a constant entropy."""
    return HEAT * (1 - t / TURN)


assert round(1000 * HEAT / TURN, 2) == 5.47 and round(ahead(298.15), 2) == 6.45


@figure("m2-14-gibbs-lines-that-cross", size=(FULL, 2.6), kind="graph",
        alt="Left: two lines that fall with the temperature and cross. The line of the hot form is steeper. The lower line is drawn full, the upper one dashed. Right: the same for zirconia in "
            "numbers. The hot form lies 6.45 kilojoules per mole above the cold one at 25 degrees, and at 1205 degrees the difference is zero.")
def lines(c):
    page(c, FULL, 2.6)
    f = pl.Frame(c, (0, 10), (0, 10), box=(0.9, 1.3, 5.6, 5.6))
    c.path([f(0, 0), f(10.5, 0)], color="ink", width=0.9, arrow="->")
    c.path([f(0, 0), f(0, 10.5)], color="ink", width=0.9, arrow="->")
    m = 5.2

    def cold(x):
        return 7.4 - 0.36 * x

    def hot(x):
        return cold(m) - 0.92 * (x - m)

    for g, ink, a, b in ((cold, COLD, 0, m), (hot, HOT, m, 10)):
        c.path([f(a, g(a)), f(b, g(b))], color=ink, width=2.4)
    c.path([f(m, cold(m)), f(10, cold(10))], color=COLD, width=1.3, dash="dashed")
    c.path([f(1.2, hot(1.2)), f(m, hot(m))], color=HOT, width=1.3, dash="dashed")
    c.point(f(m, cold(m)), color="ink", r=3.4)
    c.segment(f(m, 0), f(m, cold(m)), color="muted", width=0.8, dash="dashed")
    say(c, 0.9, 6.1, "Gibbs energy", pos="right")
    say(c, 3.3, 0.35, "temperature")
    say(c, f(m, 0)[0], 0.95, "$T_0$")
    say(c, *f(1.9, 4.9), "cold form", color=COLD)
    say(c, *f(7.0, 1.2), "hot form", color=HOT, pos="center")
    say(c, 5.75, f(10, cold(10))[1], "waits", color=COLD, pos="right")
    say(c, *f(3.6, 9.5), "waits", color=HOT)
    g = pl.Frame(c, (0, 2000), (-3, 7.5), box=(8.3, 1.3, 12.6, 5.6))
    g.axes(x="", y="", xticks=[0, 500, 1000, 1500, 2000], yticks=[-2, 0, 2, 4, 6], yticklabels=["\N{MINUS SIGN}2", "0", "2", "4", "6"])
    c.segment(g(0, 0), g(2000, 0), color=COLD, width=2.0)
    c.path([g(298, ahead(298)), g(2000, ahead(2000))], color=HOT, width=2.4)
    c.point(g(298, ahead(298)), color="ink", r=3)
    c.point(g(TURN, 0), color="ink", r=3.4)
    say(c, g(420, 0)[0], g(0, 6.7)[1], "6.45 at 25 °C", pos="right")
    say(c, g(1500, 0)[0], g(0, 0.85)[1], "1205 °C", pos="right")
    say(c, 7.35, 6.1, "above the cold form, kJ/mol", pos="right")
    say(c, 10.45, 0.35, "temperature in K")
