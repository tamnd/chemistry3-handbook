"""Q2, Chapter 9, fig:spr-valley. The energy of a ball in a valley over two turns by the two rules."""

from _q2_09 import FIELD, FULL, WARN, graph, page, pi, through, words

from chb.figlib import figure


@figure("q2-09-ball-in-a-valley-energy", size=(FULL, 2.6), kind="graph",
        alt="The energy of a ball that swings in a valley, over two full swings, with forty steps for each swing. With the simple rule "
            "the energy climbs to seven times the start. With the better rule it stays at the start, on a flat line.")
def fig(c):
    page(c, FULL, 2.6)
    f = graph(c, (1.3, 1.5, 9.4, 5.5), (0, 2), (0, 8), (0, 0.5, 1, 1.5, 2), (0, 2, 4, 6, 8), "time / swings", "energy / energy at the start")
    h, ends = 2 * pi / 40, []
    for better, hue in ((False, WARN), (True, FIELD)):
        x, v, line = 1.0, 0.0, [(0, 1.0)]
        for i in range(80):
            if better:
                y = x + h * v - h * h * x / 2
                x, v = y, v - h * (x + y) / 2
            else:
                x, v = x + h * v, v - h * x
            line.append(((i + 1) / 40, x * x + v * v))
        through(c, f, line, color=hue, width=1.8)
        ends.append((line[-1][1], max(e for _, e in line), min(e for _, e in line)))
    assert round(ends[0][0], 1) == 7.0 and 0.99 < ends[1][2] and ends[1][1] < 1.01, ends
    words(c, 9.7, f(0, 7.0)[1], "the simple rule", pos="right", color=WARN)
    words(c, 9.7, f(0, 1.0)[1], "the better rule", pos="right", color=FIELD)
