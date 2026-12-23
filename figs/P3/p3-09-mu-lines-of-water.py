"""P3, Chapter 9, fig:ice-mu-lines. The potentials of ice, water and steam at 1 atm, and the part near 0 degrees with the line of water laid flat."""

from _p3_09 import ICE, S_ICE, S_STEAM, S_WATER, STEAM, T0, TB, WATER, curve, dot, draw, gap, graph, mu, page, words

from chb.figlib import FULL, figure


@figure("p3-09-mu-lines-of-water", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Two graphs. Upper one: chemical potential against temperature from 200 to 430 kelvin. All three lines fall. Ice is lowest up to 0 degrees, water from 0 to 100 degrees, steam above, and steam is steepest. "
            "Lower one: the potential of ice minus that of water from minus 20 to plus 20 degrees, a line that climbs through zero at 0 degrees.")
def lines(c):
    page(c, FULL, 3.6)
    f = graph(c, (200, 430), (-16, 18), (1.35, 4.35, 9.6, 8.35), (200, 250, 300, 350, 400), (-10, 0, 10), "temperature in K", r"$\mu$ \strut in kJ/mol, zero for ice at 0 °C", down=0.82, up=0.45, left=1.2)
    for name, a, b, col in (("ice", 200, 330, ICE), ("water", 215, 430, WATER), ("steam", 215, 430, STEAM)):
        draw(c, f, [(T, v) for T, v in curve(lambda T, n=name: mu(n, T) / 1000, a, b) if -16 < v < 18], col, 1.0)
    for name, a, b, col in (("ice", 200, T0, ICE), ("water", T0, TB, WATER), ("steam", TB, 430, STEAM)):
        draw(c, f, [q for q in curve(lambda T, n=name: mu(n, T) / 1000, a, b) if q[1] > -16], col, 3.0)
    for T in (T0, TB):
        y = mu("water", T) / 1000
        dot(c, f(T, y), "ink", 0.09)
        c.path([tuple(f(T, y)), tuple(f(T, -16))], color="muted", width=0.7, dash="dashed")
    words(c, *(f(T0, -14.2) + (0.12, 0)), "0 °C", "mutedtext", pos="right")
    words(c, *(f(TB, 12.8) + (0.12, 0)), "100 °C", "mutedtext", pos="right")
    c.path([tuple(f(TB, -16)), tuple(f(TB, 12))], color="muted", width=0.7, dash="dashed")
    words(c, *f(276, 14), "steam", STEAM, pos="right")
    for k, (n, S, col) in enumerate((("steam", S_STEAM, STEAM), ("water", S_WATER, WATER), ("ice", S_ICE, ICE))):
        words(c, 9.95, 7.9 - 0.95 * k, n, col, pos="right")
        words(c, 9.95, 7.48 - 0.95 * k, f"slope $-{S:.0f}$ J/(mol K)", "mutedtext", pos="right", size="footnotesize")
    g = graph(c, (-20, 20), (-0.5, 0.5), (1.35, 1.1, 9.6, 2.85), (-20, -10, 0, 10, 20), (-0.4, 0, 0.4), "temperature in °C", "", down=0.82)
    draw(c, g, curve(lambda t: 0.0, -20, 0, 2), WATER, 1.0)
    draw(c, g, curve(lambda t: -gap(273.15 + t) / 1000, 0, 20), ICE, 1.0)
    draw(c, g, curve(lambda t: -gap(273.15 + t) / 1000, -20, 0), ICE, 3.0)
    draw(c, g, curve(lambda t: 0.0, 0, 20, 2), WATER, 3.0)
    dot(c, g(0, 0), "ink", 0.09)
    words(c, *(g(-13, -0.17)), "ice", ICE)
    words(c, *(g(12, -0.15)), "water, laid flat", WATER)
    words(c, 9.95, 2.35, r"$\mu - \mu_\mathrm{water}$", pos="right")
    words(c, 9.95, 1.85, "in kJ/mol", "mutedtext", pos="right")
    assert round(gap(263.15) / 1000, 2) == 0.21
