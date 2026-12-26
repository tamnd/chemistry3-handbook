"""T1, Chapter 10, Section 2. A tank with a dead corner, and what its outflow does on a logarithmic scale."""

from _t1_10 import FULL, GREY, IN, OUT, SALT, arrow, curve, dot, figure, grains, math, page, plot, poly, stirrer, stream, tank, tap, words

H = 3.1


def corner():
    """100 L, of which 20 L sit behind a wall and trade 0.5 L/min with the rest. 5 L/min go through the 80 L."""
    a = b = 1.0
    out, h = [(0, a, b)], 0.01
    for k in range(1, 12001):
        a, b = a + h * (-5 * a - 0.5 * (a - b)) / 80, b + h * 0.5 * (a - b) / 20
        if k % 100 == 0:
            out.append((k * h, a, b))
    return out


ROWS = corner()
assert [round(ROWS[t][1], 3) for t in (20, 40, 60, 80, 100)] == [0.315, 0.125, 0.062, 0.036, 0.022]
assert abs(0.8 * ROWS[60][1] + 0.2 * ROWS[60][2] - 0.126) < 0.002


@figure("t1-10-not-stirred", size=(FULL, H), kind="graph",
        alt="Left: a tank with a stirrer, and a corner behind a wall where many dots of salt sit. Right: the salt of the outflow in percent on a logarithmic scale against the time to 120 minutes. The well stirred tank is a straight dashed line down to 0.25 percent. The tank with the corner falls a little faster at first, crosses the line near 50 minutes and then falls far more slowly, to 1.4 percent at 120 minutes.")
def way(c):
    page(c, FULL, H)
    tank(c, 0.7, 1.4, 4.6, 4.7, 2.7)
    c.segment((3.7, 1.75), (3.7, 4.6), width=1.4)
    grains(c, (0.85, 1.55, 3.55, 3.95), 12)
    grains(c, (3.82, 1.52, 4.5, 3.95), 24, seed=3)
    stirrer(c, 2.2, 2.1, 5.2, 0.55)
    stream(c, 1.2, 4.1, 5.0, 0.14)
    tap(c, 1.2, 5.0, 0.28)
    arrow(c, [(0.7, 1.75), (0.15, 1.75)], "gone")
    words(c, 2.2, 0.95, "80 L", colour=GREY)
    words(c, 4.15, 0.95, "20 L", colour=GREY)
    words(c, 3.75, 5.6, "the dead corner", colour=SALT)
    c.segment((4.1, 5.4), (4.15, 4.2), color="muted", width=0.6)
    at = plot(c, (6.6, 1.1, 12.7, 6.7), (0, 122), (0.2, 130), (0, 30, 60, 90, 120), (1, 10, 100), "Time, min", "Salt in the outflow, percent", grid=True, log=True)
    curve(c, at, lambda t: 100 * math.exp(-t / 20), 0, 120, GREY, width=1.3, dash="dashed")
    poly(c, at, [(t, 100 * a) for t, a, b in ROWS], OUT)
    dot(c, at(60, 100 * ROWS[60][1]), OUT)
    words(c, at(66, 1)[0], at(0, 13)[1], "with the corner", pos="right", colour=OUT)
    words(c, at(76, 1)[0], at(0, 0.5)[1], "well stirred", pos="left", colour=GREY)
