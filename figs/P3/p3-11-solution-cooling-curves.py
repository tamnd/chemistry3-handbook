"""P3, Chapter 11, fig:osm-solution-cooling. Three cooling curves, a sketch with the right temperatures and shares."""

from _p3_11 import BRINE, EDGE, HYDRATE, HYDRATED, ICE, LOWEST, arrowhead, dot, draw, freezes, page, percent, physics, strength, top, words

from chb.figlib import FULL, figure

SALT_IN_HYDRATE = 100 * 58.44 / (58.44 + 2 * 18.015)


def side(t):
    """Percent of salt in the brine that stands beside the hydrate."""
    rows = sorted(HYDRATED)
    for (a, u), (b, v) in zip(rows, rows[1:]):
        if a <= t <= b:
            return u + (t - a) / (b - a) * (v - u)
    raise ValueError(t)


def path(w):
    """(heat that has left, degrees) of a cup with w percent of salt from 10 to -30 degrees, and the share of brine at the lowest point."""
    out, q, part = [(0.0, 10.0)], 0.0, 1.0
    if abs(w - EDGE) < 0.01:
        t0 = LOWEST
    elif w < EDGE:
        t0 = freezes(w)
    else:
        t0 = next(t / 100 for t in range(0, -2110, -1) if side(t / 100) <= w)
    q += 3.6 * (10 - t0)
    out.append((q, t0))
    n = 60
    for k in range(1, n + 1):
        if t0 == LOWEST:
            break
        t = t0 + (LOWEST - t0) * k / n
        s = percent(strength("NaCl", -t)) if w < EDGE and t > LOWEST else (EDGE if t <= LOWEST else side(t))
        new = w / s if w < EDGE else (SALT_IN_HYDRATE - w) / (SALT_IN_HYDRATE - s)
        q += (334 if w < EDGE else 200) * max(part - new, 0) + 3.0 * (t0 - LOWEST) / n
        part = new
        out.append((q, t))
    q += 250 * part
    out += [(q, LOWEST), (q + 2.0 * 8.9, -30.0)]
    return out, t0, part


@figure("p3-11-solution-cooling-curves", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Three sketches of temperature against the heat that has left, each from 10 to minus 30 degrees. With 5 percent of salt the curve bends at minus 3 degrees, falls slowly and has a short flat part at minus 21.1. With 23.3 percent there is one long flat part and no bend. With 25 percent there is a bend at minus 10 degrees and a flat part nearly as long.")
def three(c):
    page(c, FULL, 3.2)
    ways = [path(5), path(EDGE), path(25)]
    assert round(ways[0][1], 1) == -3.0 and round(ways[2][1]) == -10, [w[1] for w in ways]
    assert [round(100 * w[2]) for w in ways] == [21, 100, 96], [w[2] for w in ways]
    end = max(w[0][-1][0] for w in ways)
    for k, ((pts, t0, part), name) in enumerate(zip(ways, ("5 percent", "23.3 percent", "25 percent"))):
        x0 = 1.0 + 4.25 * k
        f = physics.Frame(c, (0, end * 1.02), (-30, 10), box=(x0, 1.0, x0 + 3.7, 6.5))
        f.axes("", "", "", "", xticks=[], yticks=[-30, -20, -10, 0, 10], over=0.1)
        if k == 0:
            top(c, 6.95, "°C", 0.35)
        words(c, x0 + 1.95, 7.5, name, size="normalsize")
        draw(c, f, [(0, LOWEST), (end, LOWEST)], "muted", 0.7, "dotted")
        draw(c, f, pts, "ink", 2.2)
        if t0 != LOWEST:
            dot(c, f(*pts[1]), ICE if k == 0 else HYDRATE, 0.1)
            words(c, *f(pts[1][0] + end * 0.05, t0 + 2.2), f"{'ice' if k == 0 else 'hydrate'}, −{abs(round(t0, 1)):g}", ICE if k == 0 else HYDRATE, pos="right", size="footnotesize")
        a, b = pts[-3][0] if t0 != LOWEST else pts[1][0], pts[-2][0]
        draw(c, f, [(a, LOWEST), (b, LOWEST)], BRINE, 3.0)
        words(c, *f((a + b) / 2 if k else a - end * 0.02, LOWEST - 3.0 if k else LOWEST - 3.0), f"{round(100 * part)}\\%", BRINE, size="footnotesize")
        words(c, x0 + 1.85, 0.45, "heat that has left", "mutedtext", size="footnotesize")
    assert arrowhead
