"""P3, Chapter 11, fig:osm-cool. A brine with 10 percent of salt cools: its path on the map and its cooling curve."""

from _p3_11 import BRINE, EDGE, ICE, LOWEST, STEAM, arrowhead, dot, draw, freezes, ice_curve, page, percent, physics, salt_map, strength, top, words

from chb.figlib import FULL, figure


def heat_left(low=LOWEST):
    """(kJ out of 1 kg, degrees) while the cup with 10 percent of salt cools: brine 3.6, ice 2.0 kJ/(kg K), melting 334 kJ/kg. A sketch."""
    q, t, out = 0.0, 10.0, [(0.0, 10.0)]
    t0 = freezes(10)
    q += 3.6 * (10 - t0)
    out.append((q, t0))
    n, liquid = 80, 1.0
    for k in range(1, n + 1):
        new = t0 + (low - t0) * k / n
        w = percent(strength("NaCl", -new))
        part = 10 / w
        q += 334 * (liquid - part) + (3.5 * part + 2.0 * (1 - part)) * (t0 - low) / n
        liquid, t = part, new
        out.append((q, new))
    q += 250 * liquid
    out.append((q, low))
    out.append((q + 2.0 * 8, low - 8))
    return out, liquid


@figure("p3-11-cool-one-brine", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Two pictures side by side. On the left the map of salt and water with a path that goes straight down at 10 percent to minus 6.5 degrees and then along the curve of ice to minus 21.1 degrees. On the right a sketch of the temperature against the heat that has left: a steep fall to minus 6.5 degrees, a slow curved fall to minus 21.1, a flat part, and a steep fall.")
def cool(c):
    page(c, FULL, 3.3)
    f = salt_map(c, (1.0, 1.25, 6.5, 7.3), xt=(0, 10, 20, 30), names="")
    t0 = freezes(10)
    path = [(10, 9), (10, t0)] + [p for p in ice_curve() if p[0] > 10]
    draw(c, f, path, "ink", 2.4)
    arrowhead(c, tuple(f(10, 5)), tuple(f(10, 1.5)), "ink", 1.8)
    words(c, *f(17, 5), "brine", BRINE)
    words(c, *f(5.6, -15), "ice and brine", ICE, size="footnotesize")
    words(c, *f(12, -25.7), "ice and hydrate", STEAM, size="footnotesize")
    curve_, part = heat_left()
    assert round(part, 2) == round(10 / EDGE, 2) == 0.43
    g = physics.Frame(c, (0, curve_[-1][0] * 1.02), (-30, 10), box=(8.0, 1.25, 13.0, 7.3))
    g.axes("", "", "", "", xticks=[], yticks=[-30, -20, -10, 0, 10], over=0.12)
    top(c, 7.72, "°C", 7.3)
    words(c, 10.5, 0.75, "heat that has left", "mutedtext")
    for t in (t0, LOWEST):
        c.segment(tuple(f(10 if t == t0 else EDGE, t)), tuple(g(0, t)), color="muted", width=0.7, dash="dotted")
    draw(c, g, curve_, "ink", 2.2)
    for p in (curve_[1], curve_[-3], curve_[-2]):
        dot(c, g(*p), BRINE, 0.08)
    for q in (path[1], path[-1]):
        dot(c, f(*q), BRINE, 0.08)
    words(c, *g(curve_[1][0] + 25, t0 + 1.7), "−6.5: ice begins", pos="right", size="footnotesize")
    words(c, *g(curve_[-2][0], LOWEST - 2.0), "−21.1: ice and hydrate", pos="left", size="footnotesize")
    words(c, *g(curve_[-1][0] * 0.62, -27.9), "all solid", STEAM, size="footnotesize")
